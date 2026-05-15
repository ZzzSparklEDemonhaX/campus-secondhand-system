from flask import abort, flash, redirect, render_template, request, session, url_for

from routes.common import current_user, get_categories, login_required, product_by_id, save_image
from services.db import execute, query


def register(app):
    @app.route("/products/<int:product_id>")
    def product_detail(product_id):
        product = product_by_id(product_id)
        if not product:
            abort(404)
        comments = query(
            """
            SELECT cm.*, u.username
            FROM comments cm
            JOIN users u ON cm.user_id = u.id
            WHERE cm.product_id=%s
            ORDER BY cm.created_at DESC
            """,
            (product_id,),
        )
        is_favorite = False
        user = current_user()
        if user:
            is_favorite = bool(
                query(
                    "SELECT id FROM favorites WHERE user_id=%s AND product_id=%s",
                    (user["id"], product_id),
                    one=True,
                )
            )
        return render_template("product_detail.html", product=product, comments=comments, is_favorite=is_favorite)

    @app.route("/products/new", methods=["GET", "POST"])
    @login_required
    def product_new():
        if request.method == "POST":
            image_path = save_image(request.files.get("image"))
            execute(
                """
                INSERT INTO products (seller_id, category_id, title, description, price, image_path, status)
                VALUES (%s, %s, %s, %s, %s, %s, 'on_sale')
                """,
                (
                    session["user_id"],
                    request.form["category_id"],
                    request.form["title"].strip(),
                    request.form.get("description", "").strip(),
                    request.form["price"],
                    image_path,
                ),
            )
            flash("商品发布成功。", "success")
            return redirect(url_for("my_products"))
        return render_template("product_form.html", product=None, categories=get_categories())

    @app.route("/products/<int:product_id>/edit", methods=["GET", "POST"])
    @login_required
    def product_edit(product_id):
        product = product_by_id(product_id)
        if not product:
            abort(404)
        user = current_user()
        if product["seller_id"] != user["id"] and user["role"] != "admin":
            abort(403)
        if request.method == "POST":
            image_path = save_image(request.files.get("image")) or product["image_path"]
            execute(
                """
                UPDATE products
                SET category_id=%s, title=%s, description=%s, price=%s, image_path=%s
                WHERE id=%s
                """,
                (
                    request.form["category_id"],
                    request.form["title"].strip(),
                    request.form.get("description", "").strip(),
                    request.form["price"],
                    image_path,
                    product_id,
                ),
            )
            flash("商品信息已更新。", "success")
            return redirect(url_for("product_detail", product_id=product_id))
        return render_template("product_form.html", product=product, categories=get_categories())

    @app.route("/products/<int:product_id>/offline", methods=["POST"])
    @login_required
    def product_offline(product_id):
        product = product_by_id(product_id)
        if not product:
            abort(404)
        user = current_user()
        if product["seller_id"] != user["id"] and user["role"] != "admin":
            abort(403)
        execute("UPDATE products SET status='offline' WHERE id=%s", (product_id,))
        flash("商品已下架。", "info")
        return redirect(request.referrer or url_for("index"))

    @app.route("/products/<int:product_id>/online", methods=["POST"])
    @login_required
    def product_online(product_id):
        product = product_by_id(product_id)
        if not product:
            abort(404)
        user = current_user()
        if product["seller_id"] != user["id"] and user["role"] != "admin":
            abort(403)
        if product["status"] == "sold":
            flash("已售出商品不能重新上架。", "warning")
            return redirect(request.referrer or url_for("index"))
        execute("UPDATE products SET status='on_sale' WHERE id=%s", (product_id,))
        flash("商品已重新上架。", "success")
        return redirect(request.referrer or url_for("product_detail", product_id=product_id))

    @app.route("/products/<int:product_id>/favorite", methods=["POST"])
    @login_required
    def toggle_favorite(product_id):
        exists = query(
            "SELECT id FROM favorites WHERE user_id=%s AND product_id=%s",
            (session["user_id"], product_id),
            one=True,
        )
        if exists:
            execute("DELETE FROM favorites WHERE id=%s", (exists["id"],))
            flash("已取消收藏。", "info")
        else:
            execute("INSERT INTO favorites (user_id, product_id) VALUES (%s, %s)", (session["user_id"], product_id))
            flash("已加入收藏。", "success")
        return redirect(url_for("product_detail", product_id=product_id))

    @app.route("/products/<int:product_id>/comments", methods=["POST"])
    @login_required
    def add_comment(product_id):
        content = request.form.get("content", "").strip()
        if content:
            execute(
                "INSERT INTO comments (product_id, user_id, content) VALUES (%s, %s, %s)",
                (product_id, session["user_id"], content),
            )
            flash("留言已发布。", "success")
        return redirect(url_for("product_detail", product_id=product_id))

    @app.route("/products/<int:product_id>/orders", methods=["POST"])
    @login_required
    def create_order(product_id):
        product = product_by_id(product_id)
        if not product or product["status"] != "on_sale":
            flash("商品不可购买。", "danger")
            return redirect(url_for("index"))
        if product["seller_id"] == session["user_id"]:
            flash("不能购买自己发布的商品。", "warning")
            return redirect(url_for("product_detail", product_id=product_id))
        execute(
            """
            INSERT INTO orders (product_id, buyer_id, seller_id, total_price)
            VALUES (%s, %s, %s, %s)
            """,
            (product_id, session["user_id"], product["seller_id"], product["price"]),
        )
        flash("下单成功，商品已标记为已售出。", "success")
        return redirect(url_for("my_orders"))

