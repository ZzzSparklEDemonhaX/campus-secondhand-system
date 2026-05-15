import os


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "campus-secondhand-dev-key")
    DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
    DB_PORT = int(os.getenv("DB_PORT", "3306"))
    DB_USER = os.getenv("DB_USER", "root")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "Hsm20031022@")
    DB_NAME = os.getenv("DB_NAME", "campus_secondhand")
    UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), "static", "uploads")
    MAX_CONTENT_LENGTH = 4 * 1024 * 1024
