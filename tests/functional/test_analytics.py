"""Functional contract tests for empty analytics date range handling."""
from datetime import date
from app.services.analytics_service import get_analytics_summary


def test_empty_analytics_period_service(db_session):
    """Verify an empty date range returns zero-valued metrics without crashing."""
    summary = get_analytics_summary(
        db_session,
        start_date=date(2025, 12, 1),
        end_date=date(2025, 12, 14),
    )
    assert summary.is_empty is True
    assert summary.total_revenue == 0.0
    assert summary.orders_processed == 0
    assert summary.conversion_rate == 0.0
    assert summary.average_order_value == 0.0
    assert summary.daily_revenue == []


def test_empty_analytics_period_api_and_page(client):
    """Verify /api/analytics and /analytics handle empty date ranges cleanly."""
    api_res = client.get("/api/analytics?start_date=2025-12-01&end_date=2025-12-14")
    assert api_res.status_code == 200
    data = api_res.json()
    assert data["is_empty"] is True
    assert data["total_revenue"] == 0.0
    assert data["orders_processed"] == 0
    assert data["conversion_rate"] == 0.0
    assert data["average_order_value"] == 0.0

    page_res = client.get("/analytics?start_date=2025-12-01&end_date=2025-12-14")
    assert page_res.status_code == 200
    assert "No Operational Activity Recorded" in page_res.text
