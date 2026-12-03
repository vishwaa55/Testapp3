"""Inventory management page and API endpoints."""
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, Request
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import InventoryItemOut, RestockRequest
from app.services.inventory_service import list_inventory, restock_product
from app.templating import templates

router = APIRouter()


@router.get("/inventory")
def inventory_page(
    request: Request,
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    """Render the inventory management page grouped by stock status."""
    items = list_inventory(db, search=search)
    in_stock = [i for i in items if i.status == "In Stock"]
    low_stock = [i for i in items if i.status == "Low Stock"]
    critical_stock = [i for i in items if i.status == "Critical Stock"]

    return templates.TemplateResponse(
        request,
        "inventory.html",
        {
            "active_page": "inventory",
            "page_title": "Inventory Management",
            "items": items,
            "in_stock": in_stock,
            "low_stock": low_stock,
            "critical_stock": critical_stock,
            "search": search or "",
        },
    )


@router.get("/api/inventory", response_model=List[InventoryItemOut])
def api_list_inventory(
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    """Return inventory items with stock classification."""
    return list_inventory(db, search=search)


@router.post("/api/inventory/{product_id}/restock", response_model=InventoryItemOut)
def api_restock_product(
    product_id: int,
    payload: RestockRequest,
    db: Session = Depends(get_db),
):
    """Restock a product by adding quantity."""
    updated = restock_product(db, product_id, payload.quantity)
    if not updated:
        raise HTTPException(status_code=404, detail="Product not found")
    return updated
