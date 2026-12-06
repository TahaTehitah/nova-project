"""Mission Control API.

create_app() builds the Flask app and registers every module in app/features/.
Each feature module defines a Blueprint called `bp`.

You never need to edit this file: write your code in your own feature file.
"""
import importlib
import pkgutil

from flask import Flask

from app import features


def create_app():
    app = Flask(__name__)
    app.json.sort_keys = False  # keep JSON keys in the order we write them

    for module_info in pkgutil.iter_modules(features.__path__):
        module = importlib.import_module(f"{features.__name__}.{module_info.name}")
        app.register_blueprint(module.bp)

    return app
