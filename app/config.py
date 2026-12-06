import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "local-only-change-before-deploy")
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///estatex.db")
    SQLALCHEMY_DATABASE_URI = DATABASE_URL.replace("postgres://", "postgresql://", 1)
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "local-only-jwt-change-before-deploy")
