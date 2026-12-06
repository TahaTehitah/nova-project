"""Crew roster: POST /api/crew and GET /api/crew

Example:  POST /api/crew   with JSON body {"name": "Ada", "role": "pilot"}
  201 -> {"id": 1, "name": "Ada", "role": "pilot"}

Example:  GET /api/crew
  200 -> [{"id": 1, "name": "Ada", "role": "pilot"}]

Rules:
  - each new crew member gets a new id (1, 2, 3, ...)
  - missing name or role, or a body that is not JSON -> 400
  - keep the crew in memory (a list in this file). It is empty again when the app restarts.

Tip: request.get_json(silent=True) returns None when the body is not JSON

The full spec is in tests/test_crew.py
"""
from flask import Blueprint, jsonify, request

bp = Blueprint("crew", __name__)


@bp.get("/api/crew")
def list_crew():
    # TODO: implement this endpoint, then delete this comment
    return jsonify(error="not implemented"), 501


@bp.post("/api/crew")
def add_crew_member():
    # TODO: implement this endpoint, then delete this comment
    return jsonify(error="not implemented"), 501
