from flask import flash, redirect, render_template, request, url_for

from routes.common import ADMIN_PAGE_SIZE, admin_required, get_categories, make_pagination, parse_page
from services.db import execute, query


def register(app):
    @app.route("/admin")
    @admin_required
    def admin_dashboard():
        stats = query(
            """
            SELECT
              (SELECT COUNT(*) FROM users) AS users,
              (SELECT COUNT(*) FROM products) AS products,
              (SELECT COUNT(*) FROM orders) AS orders,
              (SELECT COALESCE(SUM(total_price), 0) FROM orders WHERE status <> 'cancelled') AS amount
            """,
            one=True,
        )
        latest_orders = query(
            """
            SELECT o.*, p.title, buyer.username AS buyer_name, seller.username AS seller_name
            FROM orders o
            JOIN products p ON o.product_id = p.id
            JOIN users buyer ON o.buyer_id = buyer.id
            JOIN users seller ON o.seller_id = seller.id
            ORDER BY o.created_at DESC
            LIMIT 6
            """
        )
        category_stats = query("SELECT * FROM v_category_stats ORDER BY product_count DESC, id ASC")
        status_stats = query(
            """
            SELECT status, COUNT(*) AS count
            FROM products
            GROUP BY status
            ORDER BY FIELD(status, 'on_sale', 'sold', 'offline', 'pending')
            """
        )
        order_stats = query(
            """
            SELECT status, COUNT(*) AS count
            FROM orders
            GROUP BY status
            ORDER BY FIELD(status, 'created', 'completed', 'cancelled', 'paid')
            """
        )
        daily_stats = query(
            """
            SELECT
              d.day,
              COUNT(o.id) AS order_count,
              COALESCE(SUM(CASE WHEN o.status <> 'cancelled' THEN o.total_price ELSE 0 END), 0) AS amount
            FROM (
              SELECT CURDATE() - INTERVAL 6 DAY AS day
              UNION ALL SELECT CURDATE() - INTERVAL 5 DAY
              UNION ALL SELECT CURDATE() - INTERVAL 4 DAY
              UNION ALL SELECT CURDATE() - INTERVAL 3 DAY
              UNION ALL SELECT CURDATE() - INTERVAL 2 DAY
              UNION ALL SELECT CURDATE() - INTERVAL 1 DAY
              UNION ALL SELECT CURDATE()
            ) d
            LEFT JOIN orders o ON DATE(o.created_at) = d.day
            GROUP BY d.day
            ORDER BY d.day
            """
        )
        return render_template(
            "admin/dashboard.html",
            stats=stats,
            latest_orders=latest_orders,
            category_stats=category_stats,
            status_stats=status_stats,
            order_stats=order_stats,
            daily_stats=daily_stats,
        )

    @app.route("/admin/users")
    @admin_required
    def admin_users():
        users = query("SELECT * FROM users ORDER BY created_at DESC")
        return render_template("admin/users.html", users=users)

    @app.route("/admin/users/<int:user_id>/toggle", methods=["POST"])
    @admin_required
    def admin_user_toggle(user_id):
        user = query("SELECT * FROM users WHERE id=%s", (user_id,), one=True)
        if user and user["role"] != "admin":
            status = "disabled" if user["status"] == "active" else "active"
            execute("UPDATE users SET status=%s WHERE id=%s", (status, user_id))
        return redirect(url_for("admin_users"))

    @app.route("/admin/categories", methods=["GET", "POST"])
    @admin_required
    def admin_categories():
        if request.method == "POST":
            execute(
                "INSERT INTO categories (name, description) VALUES (%s, %s)",
                (request.form["name"].strip(), request.form.get("description", "").strip()),
            )
            flash("分类已新增。", "success")
            return redirect(url_for("admin_categories"))
        return render_template("admin/categories.html", categories=get_categories())

    @app.route("/admin/categories/<int:category_id>/edit", methods=["POST"])
    @admin_required
    def admin_category_edit(category_id):
        execute(
            "UPDATE categories SET name=%s, description=%s WHERE id=%s",
            (request.form["name"].strip(), request.form.get("description", "").strip(), category_id),
        )
        return redirect(url_for("admin_categories"))

    @app.route("/admin/categories/<int:category_id>/delete", methods=["POST"])
    @admin_required
    def admin_category_delete(category_id):
        product_count = query(
            "SELECT COUNT(*) AS count FROM products WHERE category_id=%s",
            (category_id,),
            one=True,
        )["count"]
        if product_count:
            flash("该分类下仍有商品，不能删除。", "warning")
        else:
            execute("DELETE FROM categories WHERE id=%s", (category_id,))
            flash("分类已删除。", "success")
        return redirect(url_for("admin_categories"))

    @app.route("/admin/products")
    @admin_required
    def admin_products():
        status = request.args.get("status", "").strip()
        page = parse_page(request.args.get("page"))
        params = []
        where = ""
        if status:
            where = "WHERE p.status=%s"
            params.append(status)
        total = query(
            f"SELECT COUNT(*) AS count FROM products p {where}",
            params,
            one=True,
        )["count"]
        pagination = make_pagination(total, page, ADMIN_PAGE_SIZE)
        offset = (pagination["page"] - 1) * ADMIN_PAGE_SIZE
        products = query(
            f"""
            SELECT p.*, c.name AS category_name, u.username AS seller_name
            FROM products p
            JOIN categories c ON p.category_id = c.id
            JOIN users u ON p.seller_id = u.id
            {where}
            ORDER BY p.created_at DESC
            LIMIT %s OFFSET %s
            """,
            params + [ADMIN_PAGE_SIZE, offset],
        )
        return render_template(
            "admin/products.html",
            products=products,
            selected_status=status,
            pagination=pagination,
        )

    @app.route("/admin/products/<int:product_id>/approve", methods=["POST"])
    @admin_required
    def admin_product_approve(product_id):
        execute("UPDATE products SET status='on_sale' WHERE id=%s AND status='pending'", (product_id,))
        flash("商品已审核通过。", "success")
        return redirect(request.referrer or url_for("admin_products"))

    @app.route("/admin/products/<int:product_id>/offline", methods=["POST"])
    @admin_required
    def admin_product_offline(product_id):
        execute("UPDATE products SET status='offline' WHERE id=%s AND status <> 'sold'", (product_id,))
        flash("商品已下架。", "info")
        return redirect(request.referrer or url_for("admin_products"))

    @app.route("/admin/products/<int:product_id>/online", methods=["POST"])
    @admin_required
    def admin_product_online(product_id):
        execute("UPDATE products SET status='on_sale' WHERE id=%s AND status <> 'sold'", (product_id,))
        flash("商品已重新上架。", "success")
        return redirect(request.referrer or url_for("admin_products"))

    @app.route("/admin/orders")
    @admin_required
    def admin_orders():
        page = parse_page(request.args.get("page"))
        total = query("SELECT COUNT(*) AS count FROM orders", one=True)["count"]
        pagination = make_pagination(total, page, ADMIN_PAGE_SIZE)
        offset = (pagination["page"] - 1) * ADMIN_PAGE_SIZE
        orders = query(
            """
            SELECT o.*, p.title, buyer.username AS buyer_name, seller.username AS seller_name
            FROM orders o
            JOIN products p ON o.product_id = p.id
            JOIN users buyer ON o.buyer_id = buyer.id
            JOIN users seller ON o.seller_id = seller.id
            ORDER BY o.created_at DESC
            LIMIT %s OFFSET %s
            """,
            (ADMIN_PAGE_SIZE, offset),
        )
        return render_template("admin/orders.html", orders=orders, pagination=pagination)

