from flask import Blueprint, jsonify
from sqlalchemy import text
from . import db

main = Blueprint("main", __name__)

@main.route("/")
def home():
    return jsonify({"message": "EstateX API Running", "status": "ok"})

@main.route("/api/health")
def health():
    try:
        db.session.execute(text("SELECT 1"))
        return jsonify({"status": "ok", "database": "connected"})
    except Exception:
        return jsonify({"status": "degraded", "database": "unavailable"}), 503
