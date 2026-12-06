"""Age on another planet: GET /api/age?years=30&planet=mars

Example:  GET /api/age?years=30&planet=mars
  200 -> {"planet": "mars", "earth_years": 30.0, "planet_years": 15.95}

Rules:
  - planet_years = years * Earth orbit_days / planet orbit_days, rounded to 2 decimals
  - missing, non-numeric or negative years -> 400
  - missing planet -> 400, unknown planet -> 404

The full spec is in tests/test_age.py
"""
from flask import Blueprint, jsonify, request

from app.planets_data import PLANETS

bp = Blueprint("age", __name__)


@bp.get("/api/age")
def age():
    # TODO: implement this endpoint, then delete this comment
    return jsonify(error="not implemented"), 501
