"""
FastAPI backend for the electronics recommender.

Run with:
    venv\Scripts\activate  (Windows)
    uvicorn backend_fastapi:app --reload --port 8000

Then call from frontend at:
    GET  /api/health
    GET  /api/products
    POST /api/recommend
"""

from __future__ import annotations

from typing import List, Any, Dict, Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from recommender import (
    get_recommendations,
    list_product_names,
    RecommendationError,
)


class RecommendRequest(BaseModel):
    product_name: str
    top_k: Optional[int] = 10


class RecommendationItem(BaseModel):
    name: str
    image: str
    link: str
    ratings: str
    no_of_ratings: str
    discount_price: str
    actual_price: str
    score: float


class RecommendResponse(BaseModel):
    product_name: str
    recommendations: List[RecommendationItem]


app = FastAPI(title="Electronics Recommender API")

# Allow all origins for dev; tighten this in production
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
async def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.get("/api/products")
async def products(limit: int = 100) -> Dict[str, Any]:
    names = list_product_names(limit=limit)
    return {"products": names}


@app.post("/api/recommend", response_model=RecommendResponse)
async def recommend(req: RecommendRequest) -> RecommendResponse:
    try:
        recs_raw = get_recommendations(
            product_name=req.product_name.strip(), top_k=req.top_k or 10
        )
    except RecommendationError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception as exc:  # pragma: no cover
        raise HTTPException(status_code=500, detail=f"Unexpected error: {exc}")

    recs = [RecommendationItem(**r) for r in recs_raw]
    return RecommendResponse(product_name=req.product_name, recommendations=recs)


if __name__ == "__main__":
    # For direct running: python backend_fastapi.py
    import uvicorn

    uvicorn.run("backend_fastapi:app", host="0.0.0.0", port=8000, reload=True)

