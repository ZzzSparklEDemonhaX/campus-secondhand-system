from routes import admin, auth, me, orders, products, public


def register_routes(app):
    public.register(app)
    auth.register(app)
    products.register(app)
    orders.register(app)
    me.register(app)
    admin.register(app)

