"""FastAPI application entry point for Meridian Retail Console."""
from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.database import SessionLocal, init_db
from app.routers import (
    analytics,
    checkout,
    dashboard,
    exports,
    integrations,
    inventory,
    orders,
    profiles,
    search,
)
from scripts.seed_demo_data import ensure_sample_files, seed_database

STATIC_DIR = Path(__file__).resolve().parent / "static"


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize database schema and deterministic seed data on startup."""
    init_db()
    ensure_sample_files()
    db = SessionLocal()
    try:
        seed_database(db, reset=False)
    finally:
        db.close()
    yield


app = FastAPI(
    title="Meridian Retail Console",
    description="Retail operations platform for orders, checkout, inventory, analytics, and exports.",
    version="1.0.0",
    lifespan=lifespan,
)

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

app.include_router(dashboard.router)
app.include_router(orders.router)
app.include_router(checkout.router)
app.include_router(inventory.router)
app.include_router(analytics.router)
app.include_router(exports.router)
app.include_router(search.router)
app.include_router(profiles.router)
app.include_router(integrations.router)
