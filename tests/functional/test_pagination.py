"""Functional contract tests for order pagination."""
from app.models import Order
from app.services.pagination_service import paginate_query


def test_pagination_consecutive_pages_no_duplicates_or_gaps(db_session):
    """Verify consecutive pages contain distinct, complete, non-overlapping records."""
    query = db_session.query(Order).order_by(Order.order_date.desc(), Order.id.asc())
    all_ids = [o.id for o in query.all()]
    assert len(all_ids) >= 20, "Seeded dataset must have at least 20 orders for 4+ pages."

    collected_ids = []
    page_size = 5
    first_page = paginate_query(query, page=1, page_size=page_size)
    assert first_page["total"] == len(all_ids)
    assert first_page["page"] == 1
    assert first_page["page_size"] == page_size

    total_pages = first_page["total_pages"]
    for page_num in range(1, total_pages + 1):
        res = paginate_query(query, page=page_num, page_size=page_size)
        assert res["page"] == page_num
        page_ids = [item.id for item in res["items"]]
        overlap = set(collected_ids).intersection(page_ids)
        assert not overlap, f"Duplicate records found on page {page_num}: {overlap}"
        collected_ids.extend(page_ids)

    assert collected_ids == all_ids, (
        f"Paginated records do not match full ordered dataset. "
        f"Missing: {set(all_ids) - set(collected_ids)}"
    )
