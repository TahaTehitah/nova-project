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
    # 1. Récupérer les paramètres de l'URL
    years_str = request.args.get("years")
    planet_name = request.args.get("planet")

    # 2. Valider le paramètre 'years'
    if years_str is None:
        return jsonify(error="Missing 'years' parameter"), 400
    try:
        years = float(years_str)
    except ValueError:
        return jsonify(error="Invalid 'years' parameter, must be a number"), 400
    
    if years < 0:
        return jsonify(error="'years' cannot be negative"), 400

    # 3. Valider le paramètre 'planet'
    if planet_name is None:
        return jsonify(error="Missing 'planet' parameter"), 400
    
    # On met en minuscules pour éviter les erreurs de casse (ex: "Mars" vs "mars")
    planet_name = planet_name.lower()
    
    if planet_name not in PLANETS:
        return jsonify(error="Unknown planet"), 404

    # 4. Faire le calcul
    # On suppose que PLANETS contient une clé "earth" avec son "orbit_days"
    # et que chaque planète a un "orbit_days".
    earth_orbit_days = PLANETS["earth"]["orbit_days"]
    planet_orbit_days = PLANETS[planet_name]["orbit_days"]
    
    planet_years = years * (earth_orbit_days / planet_orbit_days)
    planet_years = round(planet_years, 2)

    # 5. Renvoyer la réponse
    return jsonify(
        planet=planet_name,
        earth_years=years,
        planet_years=planet_years
    )