import os
from functools import wraps
from math import ceil
from uuid import uuid4

from flask import abort, current_app, flash, redirect, request, session, url_for

from services.db import query


ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}
FRONT_PAGE_SIZE = 12
ADMIN_PAGE_SIZE = 12


def current_user():
    user_id = session.get("user_id")
    if not user_id:
        return None
    return query("SELECT * FROM users WHERE id=%s", (user_id,), one=True)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            flash("请先登录后再操作。", "warning")
            return redirect(url_for("login", next=request.path))
        return view(*args, **kwargs)

    return wrapped


def admin_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        user = current_user()
        if not user or user["role"] != "admin":
            abort(403)
        return view(*args, **kwargs)

    return wrapped


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def parse_page(value):
    try:
        page = int(value)
    except (TypeError, ValueError):
        return 1
    return max(page, 1)


def make_pagination(total, page, per_page):
    pages = max(ceil(total / per_page), 1)
    page = min(max(page, 1), pages)
    return {
        "page": page,
        "per_page": per_page,
        "total": total,
        "pages": pages,
        "has_prev": page > 1,
        "has_next": page < pages,
    }


def save_image(file):
    if not file or not file.filename or not allowed_file(file.filename):
        return None
    ext = file.filename.rsplit(".", 1)[1].lower()
    saved_name = f"{uuid4().hex}.{ext}"
    file.save(os.path.join(current_app.config["UPLOAD_FOLDER"], saved_name))
    return f"uploads/{saved_name}"


def get_categories():
    return query("SELECT * FROM categories ORDER BY id")


def product_by_id(product_id):
    return query(
        """
        SELECT p.*, c.name AS category_name, u.username AS seller_name, u.phone AS seller_phone
        FROM products p
        JOIN categories c ON p.category_id = c.id
        JOIN users u ON p.seller_id = u.id
        WHERE p.id=%s
        """,
        (product_id,),
        one=True,
    )


def order_by_id(order_id):
    return query(
        """
        SELECT o.*, p.title AS product_title, p.status AS product_status
        FROM orders o
        JOIN products p ON o.product_id = p.id
        WHERE o.id=%s
        """,
        (order_id,),
        one=True,
    )

