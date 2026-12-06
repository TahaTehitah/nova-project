"""Mission name generator: GET /api/mission-name?seed=42

Example:  GET /api/mission-name?seed=42
  200 -> {"seed": 42, "name": "COSMIC-FALCON-17"}   (your exact name may differ)

Rules:
  - name format: ADJECTIVE-NOUN-NN (one word from each list below + a 2-digit number 10-99)
  - same seed -> always the same name
  - no seed -> a random name, and "seed" is null
  - seed that is not a whole number -> 400

Tip: random.Random(seed) gives you a generator that repeats for the same seed

The full spec is in tests/test_mission_name.py
"""
from flask import Blueprint, jsonify, request

bp = Blueprint("mission_name", __name__)

ADJECTIVES = ["BRAVE", "COSMIC", "GOLDEN", "LUNAR", "RAPID", "SILENT", "SOLAR", "STELLAR"]
NOUNS = ["COMET", "EAGLE", "FALCON", "NEBULA", "ORION", "PHOENIX", "PULSAR", "VOYAGER"]


@bp.get("/api/mission-name")
def mission_name():
    # TODO: implement this endpoint, then delete this comment
    return jsonify(error="not implemented"), 501
