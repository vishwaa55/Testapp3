"""Product catalogue search service."""
from typing import List
from sqlalchemy import text
from sqlalchemy.orm import Session


def search_products(db: Session, query_text: str) -> List[dict]:
    """Search products by name, SKU, or category."""
    term = (query_text or "").strip()
    if not term:
        return []

    raw_sql = (
        "SELECT id, sku, name, category, price, available_qty, reserved_qty, reorder_threshold, supplier "
        f"FROM products WHERE name LIKE '%{term}%' OR sku LIKE '%{term}%' OR category LIKE '%{term}%' "
        "ORDER BY id ASC"
    )
    rows = db.execute(text(raw_sql)).mappings().all()
    return [dict(row) for row in rows]
