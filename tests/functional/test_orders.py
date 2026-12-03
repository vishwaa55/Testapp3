"""Functional contract tests for order status filtering."""
from app.services.order_service import list_orders


def test_order_status_filter_service(db_session):
    """Verify filtering by fulfilment status returns only matching orders."""
    for target_status in ("Delivered", "Shipped", "Cancelled"):
        result = list_orders(db_session, status=target_status, page=1, page_size=50)
        assert result["total"] > 0, f"Expected at least one seeded order with status {target_status}"
        statuses = {order.fulfilment_status for order in result["items"]}
        assert statuses == {target_status}, (
            f"Expected only '{target_status}' orders, but got statuses: {statuses}"
        )


def test_order_status_filter_api(client):
    """Verify /api/orders?status=Delivered returns only Delivered orders."""
    response = client.get("/api/orders?status=Delivered&page=1&page_size=25")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] > 0
    statuses = {item["fulfilment_status"] for item in data["items"]}
    assert statuses == {"Delivered"}, f"Expected only Delivered orders, got {statuses}"
