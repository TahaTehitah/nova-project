"""Distance converter: GET /api/convert?value=1&from=au&to=km

Example:  GET /api/convert?value=1&from=au&to=km
  200 -> {"value": 1.0, "from": "au", "to": "km", "result": 149597870.7}

Rules:
  - supported units: km, au (astronomical unit), ly (light year)
  - result rounded to 2 decimals
  - missing or non-numeric value -> 400
  - missing or unknown unit -> 400

The full spec is in tests/test_convert.py
"""
from flask import Blueprint, jsonify, request

from app.planets_data import KM_PER_AU, KM_PER_LIGHT_YEAR

bp = Blueprint("convert", __name__)


@bp.get("/api/convert")
def convert():
    # TODO: implement this endpoint, then delete this comment
    return jsonify(error="not implemented"), 501
