"""Operational analytics aggregation service."""
from datetime import date
from typing import Dict, List
from sqlalchemy.orm import Session

from app.models import AnalyticsDaily
from app.schemas import AnalyticsSummary


def get_analytics_summary(db: Session, start_date: date, end_date: date) -> AnalyticsSummary:
    """Aggregate revenue, order volume, conversion rate, and category breakdown for a date range."""
    rows = (
        db.query(AnalyticsDaily)
        .filter(AnalyticsDaily.date >= start_date, AnalyticsDaily.date <= end_date)
        .order_by(AnalyticsDaily.date.asc())
        .all()
    )

    total_revenue = round(sum(r.revenue for r in rows), 2)
    orders_processed = sum(r.orders_count for r in rows)
    total_visits = sum(r.visits for r in rows)

    average_order_value = round(total_revenue / orders_processed, 2)
    conversion_rate = round((orders_processed / total_visits) * 100.0, 2)

    sales_by_category: Dict[str, float] = {}
    daily_totals: Dict[str, float] = {}
    for row in rows:
        sales_by_category[row.category] = round(sales_by_category.get(row.category, 0.0) + row.revenue, 2)
        day_key = row.date.isoformat()
        daily_totals[day_key] = round(daily_totals.get(day_key, 0.0) + row.revenue, 2)

    daily_revenue: List[Dict[str, object]] = [
        {"date": day, "revenue": rev} for day, rev in sorted(daily_totals.items())
    ]

    return AnalyticsSummary(
        start_date=start_date,
        end_date=end_date,
        total_revenue=total_revenue,
        orders_processed=orders_processed,
        conversion_rate=conversion_rate,
        average_order_value=average_order_value,
        is_empty=len(rows) == 0,
        sales_by_category=sales_by_category,
        daily_revenue=daily_revenue,
    )
