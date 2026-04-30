from flask import Blueprint, jsonify
from services.cache import CACHE

stats_bp = Blueprint("stats", __name__)

@stats_bp.route("/stats")
def get_stats():
    return jsonify(CACHE["stats"])