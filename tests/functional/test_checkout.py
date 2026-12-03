"""Functional contract tests for checkout pricing calculations."""
from app.services.pricing_service import calculate_checkout


def test_discount_applied_before_tax_service():
    """Verify coupon discount is deducted before calculating tax."""
    result = calculate_checkout(subtotal=1000.0, coupon_code="SAVE10", tax_rate=5.0, shipping=0.0)
    assert result.discount_percent == 10.0
    assert result.discount_amount == 100.0
    assert result.taxable_amount == 900.0, (
        f"Expected taxable_amount 900.0 after 10% discount on 1000.0, got {result.taxable_amount}"
    )
    assert result.tax_amount == 45.0, f"Expected tax_amount 45.0 (5% of 900.0), got {result.tax_amount}"
    assert result.final_total == 945.0, f"Expected final_total 945.0, got {result.final_total}"


def test_checkout_api_discount_before_tax(client):
    """Verify /api/checkout/calculate computes discount before tax."""
    response = client.post(
        "/api/checkout/calculate",
        json={"subtotal": 1000.0, "coupon_code": "SAVE10", "tax_rate": 5.0, "shipping": 0.0},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["taxable_amount"] == 900.0
    assert data["tax_amount"] == 45.0
    assert data["final_total"] == 945.0
