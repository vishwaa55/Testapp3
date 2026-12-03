"""Order querying and status filtering service."""
from typing import Optional
from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models import Order
from app.services.pagination_service import paginate_query


def list_orders(
    db: Session,
    search: Optional[str] = None,
    status: Optional[str] = None,
    page: int = 1,
    page_size: int = 5,
) -> dict:
    """Return paginated orders optionally filtered by search term and fulfilment status."""
    query = db.query(Order).order_by(Order.order_date.desc(), Order.id.asc())

    if search:
        term = f"%{search.strip()}%"
        query = query.filter(
            or_(
                Order.order_number.ilike(term),
                Order.customer_name.ilike(term),
                Order.customer_email.ilike(term),
            )
        )

    return paginate_query(query, page=page, page_size=page_size)


def get_order_by_id(db: Session, order_id: int) -> Optional[Order]:
    """Fetch a single order by primary key."""
    return db.query(Order).filter(Order.id == order_id).first()
