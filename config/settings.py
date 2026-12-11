import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-prod")
    DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///database/app.db")
    DEBUG = False
