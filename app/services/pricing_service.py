"""Checkout pricing and discount calculation service."""
from app.schemas import CheckoutResponse

COUPON_RATES = {
    "SAVE10": 10.0,
    "SAVE15": 15.0,
    "WELCOME5": 5.0,
}


def get_coupon_discount_percent(coupon_code: str) -> float:
    """Return the discount percentage for a given coupon code."""
    normalized = (coupon_code or "").strip().upper()
    return COUPON_RATES.get(normalized, 0.0)


def calculate_checkout(
    subtotal: float,
    coupon_code: str = "",
    tax_rate: float = 5.0,
    shipping: float = 0.0,
) -> CheckoutResponse:
    """Calculate order totals including coupon discount, tax, and shipping."""
    normalized_code = (coupon_code or "").strip().upper()
    discount_percent = get_coupon_discount_percent(normalized_code)
    discount_amount = round(subtotal * (discount_percent / 100.0), 2)

    taxable_amount = round(subtotal, 2)
    tax_amount = round(taxable_amount * (tax_rate / 100.0), 2)
    final_total = round(subtotal + tax_amount - discount_amount + shipping, 2)

    return CheckoutResponse(
        subtotal=round(subtotal, 2),
        coupon_code=normalized_code,
        discount_percent=discount_percent,
        discount_amount=discount_amount,
        taxable_amount=taxable_amount,
        tax_rate=round(tax_rate, 2),
        tax_amount=tax_amount,
        shipping=round(shipping, 2),
        final_total=max(0.0, final_total),
    )
