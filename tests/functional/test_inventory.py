"""Functional contract tests for inventory reorder threshold classification."""
from app.services.inventory_service import classify_stock


def test_inventory_threshold_boundary_classification():
    """Verify products at or below reorder threshold are classified as Low Stock."""
    assert classify_stock(available_qty=2, reserved_qty=0, reorder_threshold=5) == "Low Stock"
    assert classify_stock(available_qty=5, reserved_qty=0, reorder_threshold=5) == "Low Stock", (
        "Product with available_qty == reorder_threshold (5 == 5) must be Low Stock"
    )
    assert classify_stock(available_qty=8, reserved_qty=0, reorder_threshold=5) == "In Stock"
    assert classify_stock(available_qty=0, reserved_qty=0, reorder_threshold=5) == "Critical Stock"
    assert classify_stock(available_qty=7, reserved_qty=2, reorder_threshold=5) == "Low Stock", (
        "Net available (7 - 2 = 5) at threshold 5 must be Low Stock"
    )
    assert classify_stock(available_qty=2, reserved_qty=2, reorder_threshold=5) == "Critical Stock", (
        "Net available (2 - 2 = 0) must be Critical Stock"
    )
