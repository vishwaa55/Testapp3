"""Checkout simulator page and calculation API."""
from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Product
from app.schemas import CheckoutRequest, CheckoutResponse
from app.services.pricing_service import calculate_checkout
from app.templating import templates

router = APIRouter()


@router.get("/checkout")
def checkout_page(request: Request, db: Session = Depends(get_db)):
    """Render the interactive checkout simulator."""
    products = db.query(Product).order_by(Product.name.asc()).all()
    initial_calc = calculate_checkout(subtotal=1000.0, coupon_code="SAVE10", tax_rate=5.0, shipping=0.0)
    return templates.TemplateResponse(
        request,
        "checkout.html",
        {
            "active_page": "checkout",
            "page_title": "Checkout Simulator",
            "products": products,
            "calc": initial_calc,
        },
    )


@router.post("/api/checkout/calculate", response_model=CheckoutResponse)
def api_calculate_checkout(payload: CheckoutRequest):
    """Calculate checkout pricing breakdown."""
    return calculate_checkout(
        subtotal=payload.subtotal,
        coupon_code=payload.coupon_code or "",
        tax_rate=payload.tax_rate,
        shipping=payload.shipping,
    )
