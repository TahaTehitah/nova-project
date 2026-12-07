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
    raw = request.args.get("km")

    # km manquant
    if raw is None:
        return jsonify(error="missing km"), 400

    # km non numérique
    try:
        km = float(raw)
    except ValueError:
        return jsonify(error="non-numeric km"), 400

    # km négatif
    if km < 0:
        return jsonify(error="negative km"), 400

    seconds = round(km / SPEED_OF_LIGHT_KM_S, 2)
    minutes = round(km / SPEED_OF_LIGHT_KM_S / 60, 2)

    return jsonify(km=km, seconds=seconds, minutes=minutes)