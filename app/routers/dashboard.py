"""Dashboard, tools, and health routes."""
from datetime import date, timedelta
from fastapi import APIRouter, Depends, Query, Request
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import ActivityLog, AnalyticsDaily, Order
from app.services.export_service import list_available_exports
from app.services.inventory_service import list_inventory
from app.templating import templates

router = APIRouter()


@router.get("/health")
def health_check():
    """Return service health status."""
    return {"status": "ok", "service": "Meridian Retail Console"}


@router.get("/")
def dashboard_page(
    request: Request,
    range_days: int = Query(14, ge=1, le=90),
    db: Session = Depends(get_db),
):
    """Render the main retail operations overview dashboard."""
    end_date = date(2026, 11, 14)
    start_date = end_date - timedelta(days=range_days - 1)

    orders_in_range = (
        db.query(Order)
        .filter(Order.order_date >= start_date, Order.order_date <= end_date)
        .order_by(Order.order_date.desc(), Order.id.asc())
        .all()
    )
    total_revenue = round(sum(o.total_amount for o in orders_in_range), 2)
    total_orders = len(orders_in_range)
    avg_order_value = round(total_revenue / total_orders, 2) if total_orders > 0 else 0.0

    inventory_items = list_inventory(db)
    low_stock_items = [i for i in inventory_items if i.status in ("Low Stock", "Critical Stock")]

    status_counts = {}
    for o in orders_in_range:
        status_counts[o.fulfilment_status] = status_counts.get(o.fulfilment_status, 0) + 1

    daily_rows = (
        db.query(AnalyticsDaily)
        .filter(AnalyticsDaily.date >= start_date, AnalyticsDaily.date <= end_date)
        .order_by(AnalyticsDaily.date.asc())
        .all()
    )
    daily_map = {}
    for row in daily_rows:
        key = row.date.strftime("%b %d")
        daily_map[key] = round(daily_map.get(key, 0.0) + row.revenue, 2)

    recent_activity = (
        db.query(ActivityLog)
        .order_by(ActivityLog.timestamp.desc())
        .limit(5)
        .all()
    )

    return templates.TemplateResponse(
        request,
        "dashboard.html",
        {
            "active_page": "dashboard",
            "page_title": "Overview Dashboard",
            "range_days": range_days,
            "total_revenue": total_revenue,
            "total_orders": total_orders,
            "avg_order_value": avg_order_value,
            "low_stock_count": len(low_stock_items),
            "low_stock_items": low_stock_items[:5],
            "recent_orders": orders_in_range[:6],
            "status_counts": status_counts,
            "revenue_labels": list(daily_map.keys()),
            "revenue_values": list(daily_map.values()),
            "recent_activity": recent_activity,
        },
    )


@router.get("/tools")
def tools_page(request: Request):
    """Render the business tools workspace."""
    exports = list_available_exports()
    return templates.TemplateResponse(
        request,
        "tools.html",
        {
            "active_page": "tools",
            "page_title": "Business Tools",
            "exports": exports,
        },
    )
