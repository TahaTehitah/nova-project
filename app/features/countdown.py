"""Launch countdown: GET /api/countdown?date=2027-03-01

How many days until the launch date?

Example:  GET /api/countdown?date=2027-03-01   (asked on 2026-12-06)
  200 -> {"date": "2027-03-01", "days_left": 85, "launched": false}

Rules:
  - the date format is YYYY-MM-DD
  - date today or in the past -> days_left 0 and launched true
  - missing or badly formatted date -> 400

Tip: look at datetime.date.fromisoformat and datetime.date.today

The full spec is in tests/test_countdown.py
"""
from flask import Blueprint, jsonify, request

bp = Blueprint("countdown", __name__)


@bp.get("/api/countdown")
def countdown():
    # TODO: implement this endpoint, then delete this comment
    return jsonify(error="not implemented"), 501
