"""WORKED EXAMPLE: GET /api/hello?name=Ada

Copy this pattern for your own endpoint:
  1. read the query parameters with request.args.get(...)
  2. if something is missing or wrong, return an error JSON and a 4xx status
  3. otherwise return the result with jsonify(...)
"""
from flask import Blueprint, jsonify, request

bp = Blueprint("hello", __name__)


@bp.get("/api/hello")
def hello():
    name = request.args.get("name")

    if not name:
        return jsonify(error="the 'name' parameter is required"), 400

    return jsonify(message=f"Hello, {name}!")
