"""Shared data. Read-only: import what you need, never change this file.

Planet values are rounded from the NASA Planetary Fact Sheet.
  gravity_ms2            surface gravity, in m/s²
  orbit_days             time to go once around the Sun, in Earth days
  distance_from_sun_mkm  average distance from the Sun, in millions of km
"""

PLANETS = {
    "mercury": {"gravity_ms2": 3.7, "orbit_days": 88.0, "distance_from_sun_mkm": 57.9},
    "venus": {"gravity_ms2": 8.9, "orbit_days": 224.7, "distance_from_sun_mkm": 108.2},
    "earth": {"gravity_ms2": 9.8, "orbit_days": 365.2, "distance_from_sun_mkm": 149.6},
    "mars": {"gravity_ms2": 3.7, "orbit_days": 687.0, "distance_from_sun_mkm": 228.0},
    "jupiter": {"gravity_ms2": 23.1, "orbit_days": 4331.0, "distance_from_sun_mkm": 778.5},
    "saturn": {"gravity_ms2": 9.0, "orbit_days": 10747.0, "distance_from_sun_mkm": 1432.0},
    "uranus": {"gravity_ms2": 8.7, "orbit_days": 30589.0, "distance_from_sun_mkm": 2867.0},
    "neptune": {"gravity_ms2": 11.0, "orbit_days": 59800.0, "distance_from_sun_mkm": 4515.0},
}

# Physical constants
SPEED_OF_LIGHT_KM_S = 299_792.458
KM_PER_AU = 149_597_870.7  # 1 astronomical unit = average Earth-Sun distance
KM_PER_LIGHT_YEAR = 9_460_730_472_580.8
