"""Inventory stock classification and restocking service."""
from typing import List, Optional
from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models import Product
from app.schemas import InventoryItemOut


def classify_stock(available_qty: int, reserved_qty: int, reorder_threshold: int) -> str:
    """Classify inventory item status based on stock levels and reorder threshold."""
    if available_qty <= 0:
        return "Critical Stock"
    if available_qty < reorder_threshold:
        return "Low Stock"
    return "In Stock"


def to_inventory_item(product: Product) -> InventoryItemOut:
    """Convert a Product ORM object into an InventoryItemOut schema."""
    net_available = max(0, product.available_qty - product.reserved_qty)
    status = classify_stock(product.available_qty, product.reserved_qty, product.reorder_threshold)
    return InventoryItemOut(
        id=product.id,
        sku=product.sku,
        name=product.name,
        category=product.category,
        price=product.price,
        available_qty=product.available_qty,
        reserved_qty=product.reserved_qty,
        net_available=net_available,
        reorder_threshold=product.reorder_threshold,
        supplier=product.supplier,
        status=status,
    )


def list_inventory(db: Session, search: Optional[str] = None) -> List[InventoryItemOut]:
    """List inventory products with computed stock classifications."""
    query = db.query(Product).order_by(Product.id.asc())
    if search:
        term = f"%{search.strip()}%"
        query = query.filter(
            or_(
                Product.name.ilike(term),
                Product.sku.ilike(term),
                Product.category.ilike(term),
                Product.supplier.ilike(term),
            )
        )
    return [to_inventory_item(p) for p in query.all()]


def restock_product(db: Session, product_id: int, quantity: int) -> Optional[InventoryItemOut]:
    """Increase available quantity for a product."""
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        return None
    product.available_qty += quantity
    db.commit()
    db.refresh(product)
    return to_inventory_item(product)
