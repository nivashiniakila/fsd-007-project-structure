from flask import Flask
from config.settings import Config

def create_app():
    app = Flask(
        __name__,
        static_folder="../public",
        static_url_path="",
        template_folder="views"
    )
    app.config.from_object(Config)

    from app.controllers.home_controller import home_bp
    app.register_blueprint(home_bp)

    return app
