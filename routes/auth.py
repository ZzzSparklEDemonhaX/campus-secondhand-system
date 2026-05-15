from flask import flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from services.db import execute, query


def register(app):
    @app.route("/register", methods=["GET", "POST"])
    def register():
        if request.method == "POST":
            username = request.form["username"].strip()
            password = request.form["password"]
            phone = request.form.get("phone", "").strip()
            email = request.form.get("email", "").strip()
            if not username or not password:
                flash("用户名和密码不能为空。", "danger")
                return redirect(url_for("register"))
            exists = query("SELECT id FROM users WHERE username=%s", (username,), one=True)
            if exists:
                flash("用户名已存在。", "danger")
                return redirect(url_for("register"))
            execute(
                """
                INSERT INTO users (username, password_hash, phone, email)
                VALUES (%s, %s, %s, %s)
                """,
                (username, generate_password_hash(password), phone, email),
            )
            flash("注册成功，请登录。", "success")
            return redirect(url_for("login"))
        return render_template("register.html")

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            username = request.form["username"].strip()
            password = request.form["password"]
            user = query("SELECT * FROM users WHERE username=%s", (username,), one=True)
            if not user or not check_password_hash(user["password_hash"], password):
                flash("用户名或密码错误。", "danger")
                return redirect(url_for("login"))
            if user["status"] != "active":
                flash("账号已被禁用，请联系管理员。", "danger")
                return redirect(url_for("login"))
            session.clear()
            session["user_id"] = user["id"]
            flash("登录成功。", "success")
            return redirect(request.args.get("next") or url_for("index"))
        return render_template("login.html")

    @app.route("/logout")
    def logout():
        session.clear()
        flash("已退出登录。", "info")
        return redirect(url_for("index"))

