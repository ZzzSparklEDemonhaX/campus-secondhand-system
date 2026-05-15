from flask import render_template, session

from routes.common import login_required
from services.db import query


def register(app):
    @app.route("/me/products")
    @login_required
    def my_products():
        products = query(
            """
            SELECT p.*, c.name AS category_name
            FROM products p
            JOIN categories c ON p.category_id = c.id
            WHERE p.seller_id=%s
            ORDER BY p.created_at DESC
            """,
            (session["user_id"],),
        )
        return render_template("my_products.html", products=products)

    @app.route("/me/orders")
    @login_required
    def my_orders():
        orders = query(
            """
            SELECT o.*, p.title, p.image_path, seller.username AS seller_name
            FROM orders o
            JOIN products p ON o.product_id = p.id
            JOIN users seller ON o.seller_id = seller.id
            WHERE o.buyer_id=%s
            ORDER BY o.created_at DESC
            """,
            (session["user_id"],),
        )
        return render_template("my_orders.html", orders=orders)

    @app.route("/me/sales")
    @login_required
    def my_sales():
        orders = query(
            """
            SELECT o.*, p.title, p.image_path, buyer.username AS buyer_name
            FROM orders o
            JOIN products p ON o.product_id = p.id
            JOIN users buyer ON o.buyer_id = buyer.id
            WHERE o.seller_id=%s
            ORDER BY o.created_at DESC
            """,
            (session["user_id"],),
        )
        return render_template("my_sales.html", orders=orders)

    @app.route("/me/favorites")
    @login_required
    def my_favorites():
        products = query(
            """
            SELECT p.*, c.name AS category_name, f.created_at AS favorite_at
            FROM favorites f
            JOIN products p ON f.product_id = p.id
            JOIN categories c ON p.category_id = c.id
            WHERE f.user_id=%s
            ORDER BY f.created_at DESC
            """,
            (session["user_id"],),
        )
        return render_template("my_favorites.html", products=products)

