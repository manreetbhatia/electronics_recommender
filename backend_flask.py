"""
Flask backend for the electronics recommender.

Run with:
    venv\Scripts\activate (Windows)
    python backend_flask.py

Then call from frontend at:
    GET  /api/products         -> list sample product names
    POST /api/recommend        -> get recommendations for a product
"""

from __future__ import annotations

from flask import Flask, jsonify, request
from flask_cors import CORS

from recommender import (
    get_recommendations,
    list_product_names,
    RecommendationError,
)


app = Flask(__name__)
CORS(app)  # allow all origins for simplicity during development


@app.route("/api/health", methods=["GET"])
def health() -> tuple:
    return jsonify({"status": "ok"}), 200


@app.route("/api/products", methods=["GET"])
def products() -> tuple:
    """
    Optional helper endpoint to fetch a list of product names
    for use in a dropdown/autocomplete in the frontend.
    """
    limit = request.args.get("limit", default=100, type=int)
    names = list_product_names(limit=limit)
    return jsonify({"products": names}), 200


@app.route("/api/recommend", methods=["POST"])
def recommend() -> tuple:
    """
    Request body (JSON):
    {
        "product_name": "Lava A1 (Candy Blue)...",
        "top_k": 10          # optional
    }
    """
    data = request.get_json(silent=True) or {}
    product_name = data.get("product_name", "").strip()
    top_k = int(data.get("top_k", 10))

    try:
        recs = get_recommendations(product_name=product_name, top_k=top_k)
        return jsonify({"product_name": product_name, "recommendations": recs}), 200
    except RecommendationError as exc:
        return jsonify({"error": str(exc)}), 400
    except Exception as exc:  # pragma: no cover - generic safety net
        return jsonify({"error": f"Unexpected error: {exc}"}), 500


if __name__ == "__main__":
    # For local development
    app.run(host="0.0.0.0", port=8000, debug=True)

