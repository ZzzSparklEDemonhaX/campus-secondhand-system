from flask import render_template, request

from routes.common import FRONT_PAGE_SIZE, get_categories, make_pagination, parse_page
from services.db import query


def register(app):
    @app.route("/")
    def index():
        keyword = request.args.get("q", "").strip()
        category_id = request.args.get("category_id", "").strip()
        sort = request.args.get("sort", "").strip()
        page = parse_page(request.args.get("page"))
        params = []
        where = ["p.status = 'on_sale'"]
        if keyword:
            where.append("(p.title LIKE %s OR p.description LIKE %s)")
            like = f"%{keyword}%"
            params.extend([like, like])
        if category_id:
            where.append("p.category_id = %s")
            params.append(category_id)

        order_by = "p.created_at DESC"
        if sort == "price_desc":
            order_by = "p.price DESC, p.created_at DESC"

        where_sql = " AND ".join(where)
        total = query(
            f"SELECT COUNT(*) AS count FROM products p WHERE {where_sql}",
            params,
            one=True,
        )["count"]
        pagination = make_pagination(total, page, FRONT_PAGE_SIZE)
        offset = (pagination["page"] - 1) * FRONT_PAGE_SIZE
        products = query(
            f"""
            SELECT p.*, c.name AS category_name, u.username AS seller_name,
                   COUNT(DISTINCT f.id) AS favorite_count,
                   COUNT(DISTINCT cm.id) AS comment_count
            FROM products p
            JOIN categories c ON p.category_id = c.id
            JOIN users u ON p.seller_id = u.id
            LEFT JOIN favorites f ON p.id = f.product_id
            LEFT JOIN comments cm ON p.id = cm.product_id
            WHERE {where_sql}
            GROUP BY p.id, c.name, u.username
            ORDER BY {order_by}
            LIMIT %s OFFSET %s
            """,
            params + [FRONT_PAGE_SIZE, offset],
        )
        stats = query(
            """
            SELECT
              (SELECT COUNT(*) FROM products WHERE status='on_sale') AS product_count,
              (SELECT COUNT(*) FROM users WHERE role='user') AS user_count,
              (SELECT COUNT(*) FROM orders) AS order_count
            """,
            one=True,
        )
        return render_template(
            "index.html",
            products=products,
            categories=get_categories(),
            keyword=keyword,
            selected_category=category_id,
            sort=sort,
            stats=stats,
            pagination=pagination,
        )

