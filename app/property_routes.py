from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from .models import Property
from . import db

property_bp = Blueprint("property", __name__)


@property_bp.route("/add", methods=["POST"])
@jwt_required()
def add_property():
    data = request.get_json(silent=True) or {}
    required = ("title", "description", "price", "location", "property_type")
    missing = [field for field in required if data.get(field) in (None, "")]
    if missing:
        return jsonify({"message": "Missing required fields", "fields": missing}), 400
    try:
        price = float(data["price"])
        if price < 0:
            raise ValueError
    except (TypeError, ValueError):
        return jsonify({"message": "Price must be a non-negative number"}), 400

    new_property = Property(
        title=str(data["title"]).strip(),
        description=str(data["description"]).strip(),
        price=price,
        location=str(data["location"]).strip(),
        property_type=str(data["property_type"]).strip(),
        user_id=int(get_jwt_identity())
    )
    db.session.add(new_property)
    db.session.commit()
    return jsonify({"message": "Property added successfully", "id": new_property.id}), 201


@property_bp.route("/", methods=["GET"])
def get_all_properties():
    properties = Property.query.order_by(Property.id.desc()).all()
    return jsonify([{
        "id": prop.id,
        "title": prop.title,
        "description": prop.description,
        "price": prop.price,
        "location": prop.location,
        "property_type": prop.property_type
    } for prop in properties])


@property_bp.route("/<int:id>", methods=["GET"])
def get_single_property(id):
    prop = Property.query.get_or_404(id)
    return jsonify({
        "id": prop.id,
        "title": prop.title,
        "description": prop.description,
        "price": prop.price,
        "location": prop.location,
        "property_type": prop.property_type
    })


@property_bp.route("/delete/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_property(id):
    prop = Property.query.get_or_404(id)
    if prop.user_id != int(get_jwt_identity()):
        return jsonify({"message": "You can only delete your own listings"}), 403
    db.session.delete(prop)
    db.session.commit()
    return jsonify({"message": "Property deleted successfully"})


@property_bp.route("/update/<int:id>", methods=["PUT"])
@jwt_required()
def update_property(id):
    prop = Property.query.get_or_404(id)
    if prop.user_id != int(get_jwt_identity()):
        return jsonify({"message": "You can only update your own listings"}), 403

    data = request.get_json(silent=True) or {}
    if "price" in data:
        try:
            price = float(data["price"])
            if price < 0:
                raise ValueError
            prop.price = price
        except (TypeError, ValueError):
            return jsonify({"message": "Price must be a non-negative number"}), 400

    for field in ("title", "description", "location", "property_type"):
        if field in data:
            setattr(prop, field, str(data[field]).strip())
    db.session.commit()
    return jsonify({"message": "Property updated successfully"})
