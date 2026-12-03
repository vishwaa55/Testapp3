"""Order management page and API endpoints."""
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, Request
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import OrderOut, PaginatedOrdersResponse
from app.services.order_service import get_order_by_id, list_orders
from app.templating import templates

router = APIRouter()


@router.get("/orders")
def orders_page(
    request: Request,
    search: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(5, ge=1, le=50),
    db: Session = Depends(get_db),
):
    """Render the order management page."""
    result = list_orders(db, search=search, status=status, page=page, page_size=page_size)
    return templates.TemplateResponse(
        request,
        "orders.html",
        {
            "active_page": "orders",
            "page_title": "Order Management",
            "orders": result["items"],
            "total": result["total"],
            "page": result["page"],
            "page_size": result["page_size"],
            "total_pages": result["total_pages"],
            "search": search or "",
            "selected_status": status or "",
            "statuses": ["Pending", "Processing", "Shipped", "Delivered", "Cancelled"],
        },
    )


@router.get("/api/orders", response_model=PaginatedOrdersResponse)
def api_list_orders(
    search: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(5, ge=1, le=50),
    db: Session = Depends(get_db),
):
    """Return paginated and filtered orders as JSON."""
    return list_orders(db, search=search, status=status, page=page, page_size=page_size)


@router.get("/api/orders/{order_id}", response_model=OrderOut)
def api_get_order(order_id: int, db: Session = Depends(get_db)):
    """Return a single order by ID."""
    order = get_order_by_id(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order
