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
    km_param = request.args.get("km")
    
    # Validation : manquant, non-numérique, ou négatif
    if km_param is None:
        return jsonify(error="Missing 'km' parameter"), 400
    
    try:
        km = float(km_param)
    except ValueError:
        return jsonify(error="Invalid 'km' value"), 400
    
    if km < 0:
        return jsonify(error="Negative 'km' value"), 400
    
    # Calcul
    seconds = round(km / SPEED_OF_LIGHT_KM_S, 2)
    minutes = round(seconds / 60, 2)
    
    return jsonify(km=km, seconds=seconds, minutes=minutes), 200