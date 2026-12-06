"""Planet info: GET /api/planets/<name>

Example:  GET /api/planets/mars
  200 -> {"name": "mars", "gravity_ms2": 3.7, "orbit_days": 687.0, "distance_from_sun_mkm": 228.0}

Rules:
  - the name is not case-sensitive (MARS, Mars and mars all work)
  - unknown planet -> 404

The full spec is in tests/test_planet_info.py
"""
from flask import Blueprint, jsonify

from app.planets_data import PLANETS

bp = Blueprint("planet_info", __name__)


@bp.get("/api/planets/<name>")
def planet_info(name):
    # TODO: implement this endpoint, then delete this comment
    return jsonify(error="not implemented"), 501
