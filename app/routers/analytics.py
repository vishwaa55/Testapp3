"""Operational analytics page and API endpoints."""
from datetime import date
from fastapi import APIRouter, Depends, Query, Request
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import AnalyticsSummary
from app.services.analytics_service import get_analytics_summary
from app.templating import templates

router = APIRouter()


@router.get("/analytics")
def analytics_page(
    request: Request,
    start_date: date = Query(date(2026, 11, 1)),
    end_date: date = Query(date(2026, 11, 14)),
    db: Session = Depends(get_db),
):
    """Render the analytics page for the selected date range."""
    summary = get_analytics_summary(db, start_date=start_date, end_date=end_date)
    return templates.TemplateResponse(
        request,
        "analytics.html",
        {
            "active_page": "analytics",
            "page_title": "Operational Analytics",
            "summary": summary,
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat(),
        },
    )


@router.get("/api/analytics", response_model=AnalyticsSummary)
def api_analytics_summary(
    start_date: date = Query(date(2026, 11, 1)),
    end_date: date = Query(date(2026, 11, 14)),
    db: Session = Depends(get_db),
):
    """Return aggregated analytics metrics as JSON."""
    return get_analytics_summary(db, start_date=start_date, end_date=end_date)
