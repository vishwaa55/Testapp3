"""Baseline smoke tests verifying application startup, pages, static assets, and seed data."""
from app.models import Order, Product


def test_health_endpoint(client):
    """Verify the /health endpoint responds with HTTP 200 and service status."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_seed_data_initialized(db_session):
    """Verify deterministic seed data is present in the temporary database."""
    assert db_session.query(Order).count() >= 20
    assert db_session.query(Product).count() >= 12


def test_dashboard_page_loads(client):
    """Verify the overview dashboard loads and displays Meridian branding."""
    response = client.get("/")
    assert response.status_code == 200
    assert "Meridian" in response.text
    assert "Total Revenue" in response.text


def test_orders_page_loads(client):
    """Verify the order management page loads."""
    response = client.get("/orders")
    assert response.status_code == 200
    assert "Order Management" in response.text


def test_checkout_page_loads(client):
    """Verify the checkout simulator page loads."""
    response = client.get("/checkout")
    assert response.status_code == 200
    assert "Checkout Simulator" in response.text


def test_inventory_page_loads(client):
    """Verify the inventory management page loads."""
    response = client.get("/inventory")
    assert response.status_code == 200
    assert "Inventory Management" in response.text


def test_analytics_page_loads(client):
    """Verify the analytics page loads for a populated date range."""
    response = client.get("/analytics?start_date=2026-11-01&end_date=2026-11-14")
    assert response.status_code == 200
    assert "Operational Analytics" in response.text


def test_tools_and_integrations_pages_load(client):
    """Verify business tools and integration settings pages load."""
    tools_res = client.get("/tools")
    assert tools_res.status_code == 200
    assert "Invoice Exports" in tools_res.text

    integ_res = client.get("/settings/integrations")
    assert integ_res.status_code == 200
    assert "Integration Settings" in integ_res.text


def test_static_assets_load(client):
    """Verify CSS and JS static assets are served."""
    css_res = client.get("/static/css/app.css")
    assert css_res.status_code == 200
    js_res = client.get("/static/js/checkout.js")
    assert js_res.status_code == 200
