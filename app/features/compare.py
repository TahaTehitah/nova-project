"""Compare two planets: GET /api/compare?a=earth&b=mars

Example:  GET /api/compare?a=earth&b=mars
  200 -> {"a": "earth", "b": "mars", "distance_mkm": 78.4, "closer_to_sun": "earth"}

Rules:
  - distance_mkm = gap between their distances from the Sun (always positive), rounded to 2 decimals
  - closer_to_sun = the planet with the smaller distance from the Sun
  - missing a or b -> 400, unknown planet -> 404

The full spec is in tests/test_compare.py
"""
from flask import Blueprint, jsonify, request

from app.planets_data import PLANETS

bp = Blueprint("compare", __name__)


@bp.get("/api/compare")
def compare():
    # TODO: implement this endpoint, then delete this comment
    return jsonify(error="not implemented"), 501
