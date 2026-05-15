from flask import abort, flash, redirect, request, url_for

from routes.common import current_user, login_required, order_by_id
from services.db import execute


def register(app):
    @app.route("/orders/<int:order_id>/cancel", methods=["POST"])
    @login_required
    def cancel_order(order_id):
        order = order_by_id(order_id)
        if not order:
            abort(404)
        user = current_user()
        if order["buyer_id"] != user["id"] and user["role"] != "admin":
            abort(403)
        if order["status"] in ("completed", "cancelled"):
            flash("当前订单状态不可取消。", "warning")
            return redirect(request.referrer or url_for("my_orders"))
        execute("UPDATE orders SET status='cancelled' WHERE id=%s", (order_id,))
        execute("UPDATE products SET status='on_sale' WHERE id=%s", (order["product_id"],))
        flash("订单已取消，商品已重新上架。", "info")
        return redirect(request.referrer or url_for("my_orders"))

    @app.route("/orders/<int:order_id>/complete", methods=["POST"])
    @login_required
    def complete_order(order_id):
        order = order_by_id(order_id)
        if not order:
            abort(404)
        user = current_user()
        if order["seller_id"] != user["id"] and user["role"] != "admin":
            abort(403)
        if order["status"] == "cancelled":
            flash("已取消订单不能完成。", "warning")
            return redirect(request.referrer or url_for("my_sales"))
        execute("UPDATE orders SET status='completed' WHERE id=%s", (order_id,))
        execute("UPDATE products SET status='sold' WHERE id=%s", (order["product_id"],))
        flash("订单已确认完成。", "success")
        return redirect(request.referrer or url_for("my_sales"))

