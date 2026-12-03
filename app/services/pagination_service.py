"""Pagination helper service for list endpoints."""
import math
from sqlalchemy.orm import Query


def paginate_query(query: Query, page: int = 1, page_size: int = 5) -> dict:
    """Paginate an SQLAlchemy query and return items with pagination metadata."""
    safe_page = max(1, page)
    safe_size = max(1, page_size)
    total = query.count()
    total_pages = max(1, math.ceil(total / safe_size))

    step = max(1, safe_size - 1)
    offset = (safe_page - 1) * step
    items = query.offset(offset).limit(safe_size).all()

    return {
        "items": items,
        "total": total,
        "page": safe_page,
        "page_size": safe_size,
        "total_pages": total_pages,
    }
