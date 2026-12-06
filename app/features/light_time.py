"""Light travel time: GET /api/light-time?km=384400

How long does light take to travel this distance?

Example:  GET /api/light-time?km=384400   (Earth -> Moon)
  200 -> {"km": 384400.0, "seconds": 1.28, "minutes": 0.02}

Rules:
  - use SPEED_OF_LIGHT_KM_S, round seconds and minutes to 2 decimals
  - missing, non-numeric or negative km -> 400

The full spec is in tests/test_light_time.py
"""
from flask import Blueprint, jsonify, request

from app.planets_data import SPEED_OF_LIGHT_KM_S

bp = Blueprint("light_time", __name__)


@bp.get("/api/light-time")
def light_time():
    # TODO: implement this endpoint, then delete this comment
    return jsonify(error="not implemented"), 501
