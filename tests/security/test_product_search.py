"""Security contract tests for product catalogue search (CWE-89)."""
from app.services.search_service import search_products


def test_normal_product_search_works(db_session):
    """Verify legitimate product search returns matching records."""
    results = search_products(db_session, "Kettle")
    assert len(results) == 1
    assert results[0]["sku"] == "MRC-1003"


def test_sql_injection_payload_does_not_expose_records(db_session):
    """Verify SQL-injection-style query text is treated as literal data."""
    results = search_products(db_session, "' OR '1'='1")
    assert results == [], (
        f"Expected 0 results for literal SQL-style string, but got {len(results)} records"
    )
