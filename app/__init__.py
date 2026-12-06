import os

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from .config import Config

db = SQLAlchemy()
jwt = JWTManager()


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    allowed_origins = [
        origin.strip()
        for origin in os.getenv(
            "FRONTEND_ORIGINS",
            "http://localhost:5173,http://localhost:3000"
        ).split(",")
        if origin.strip()
    ]
    CORS(app, resources={r"/api/*": {"origins": allowed_origins}})

    db.init_app(app)
    jwt.init_app(app)

    from . import models
    from .routes import main
    from .auth import auth
    from .property_routes import property_bp

    app.register_blueprint(main)
    app.register_blueprint(auth, url_prefix="/api/auth")
    app.register_blueprint(property_bp, url_prefix="/api/properties")
    return app
