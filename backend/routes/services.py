from flask import Blueprint, jsonify
from services.cache import CACHE

services_bp = Blueprint("services", __name__)

@services_bp.route("/services")
def get_services():
    return jsonify(CACHE["services"])