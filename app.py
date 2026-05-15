import os

from flask import Flask

from config import Config
from routes import register_routes
from routes.common import current_user
from services.db import init_app


app = Flask(__name__)
app.config.from_object(Config)
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
init_app(app)


@app.context_processor
def inject_globals():
    return {"current_user": current_user()}


register_routes(app)


if __name__ == "__main__":
    app.run(debug=True)
