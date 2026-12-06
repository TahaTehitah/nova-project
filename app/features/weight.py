"""Weight on another planet: GET /api/weight?kg=70&planet=mars

Example:  GET /api/weight?kg=70&planet=mars
  200 -> {"planet": "mars", "earth_kg": 70.0, "planet_kg": 26.43}

Rules:
  - planet_kg = kg * planet gravity / Earth gravity, rounded to 2 decimals
  - missing, non-numeric or negative kg -> 400
  - missing planet -> 400, unknown planet -> 404

The full spec is in tests/test_weight.py
"""
from flask import Blueprint, jsonify, request

from app.planets_data import PLANETS

bp = Blueprint("weight", __name__)


@bp.get("/api/weight")
def weight():
    # TODO: implement this endpoint, then delete this comment
    return jsonify(error="not implemented"), 501
