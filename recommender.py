"""
Shared recommendation logic for both Flask and FastAPI backends.

Expects:
- data.pkl: pickled pandas DataFrame with at least a 'name' column
- similarity.pkl: pickled numpy array with cosine similarity scores
"""

from __future__ import annotations

import pickle
from functools import lru_cache
from typing import List, Dict, Any

import numpy as np
import pandas as pd


DATA_PKL_PATH = "data.pkl"
SIMILARITY_PKL_PATH = "similarity.pkl"


class RecommendationError(Exception):
    """Custom exception for recommendation-related errors."""


@lru_cache(maxsize=1)
def _load_data() -> pd.DataFrame:
    try:
        with open(DATA_PKL_PATH, "rb") as f:
            df: pd.DataFrame = pickle.load(f)
    except FileNotFoundError as exc:
        raise RecommendationError(
            f"{DATA_PKL_PATH} not found. Run generate_pickle.py first."
        ) from exc
    if "name" not in df.columns:
        raise RecommendationError("DataFrame must contain a 'name' column.")
    return df


@lru_cache(maxsize=1)
def _load_similarity() -> np.ndarray:
    try:
        with open(SIMILARITY_PKL_PATH, "rb") as f:
            sim: np.ndarray = pickle.load(f)
    except FileNotFoundError as exc:
        raise RecommendationError(
            f"{SIMILARITY_PKL_PATH} not found. Run generate_pickle.py first."
        ) from exc
    return sim


def get_recommendations(product_name: str, top_k: int = 10) -> List[Dict[str, Any]]:
    """
    Return top_k similar products for the given product name.

    Each result item is a dict with:
    - name
    - image
    - link
    - ratings
    - no_of_ratings
    - discount_price
    - actual_price
    - score (similarity score)
    """
    if not product_name:
        raise RecommendationError("Product name must not be empty.")

    electronics = _load_data()
    similarity = _load_similarity()

    # Find index of the product
    matches = electronics.index[electronics["name"] == product_name].tolist()
    if not matches:
        raise RecommendationError(f"Product not found: {product_name}")

    product_index = matches[0]

    # Enumerate similarity scores for that product
    similarity_list = list(enumerate(similarity[product_index]))

    # Sort by similarity (descending), skip the product itself [1:]
    top_similar = sorted(
        similarity_list, key=lambda x: x[1], reverse=True
    )[1 : top_k + 1]

    results: List[Dict[str, Any]] = []
    for idx, score in top_similar:
        row = electronics.loc[idx]
        results.append(
            {
                "name": str(row.get("name", "")),
                "image": str(row.get("image", "")),
                "link": str(row.get("link", "")),
                "ratings": str(row.get("ratings", "")),
                "no_of_ratings": str(row.get("no_of_ratings", "")),
                "discount_price": str(row.get("discount_price", "")),
                "actual_price": str(row.get("actual_price", "")),
                "score": float(score),
            }
        )

    return results


def list_product_names(limit: int = 100) -> List[str]:
    """Return up to `limit` product names for autocomplete/dropdown."""
    df = _load_data()
    return df["name"].dropna().astype(str).head(limit).tolist()


if __name__ == "__main__":
    # Simple manual test
    try:
        names = list_product_names(5)
        print("Sample products:")
        for n in names:
            print("-", n)
        if names:
            recs = get_recommendations(names[0], top_k=5)
            print("\nRecommendations for:", names[0])
            for r in recs:
                print("-", r["name"], f"(score={r['score']:.3f})")
    except RecommendationError as e:
        print("Error:", e)

