"""Product catalogue search and shipping formula preview endpoints."""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import FormulaRequest, FormulaResponse
from app.services.formula_service import evaluate_shipping_formula
from app.services.search_service import search_products

router = APIRouter()


@router.get("/api/search/products")
def api_search_products(
    q: str = Query("", max_length=200),
    db: Session = Depends(get_db),
):
    """Search the product catalogue by text query."""
    results = search_products(db, q)
    return {"query": q, "count": len(results), "results": results}


@router.post("/api/tools/formula-preview", response_model=FormulaResponse)
def api_formula_preview(payload: FormulaRequest):
    """Evaluate a shipping pricing formula preview."""
    try:
        cost = evaluate_shipping_formula(payload.formula, payload.subtotal)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    return FormulaResponse(
        formula=payload.formula,
        subtotal=payload.subtotal,
        shipping_cost=cost,
    )
