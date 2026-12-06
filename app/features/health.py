"""Health check: GET /health

Used by tools (CI, Docker, load balancers) to check the app is running.
"""
from flask import Blueprint, jsonify

bp = Blueprint("health", __name__)


@bp.get("/health")
def health():
    return jsonify(status="ok")
