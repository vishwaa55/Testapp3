# Meridian Retail Console

Meridian Retail Console is a lightweight retail operations platform for store administrators and operations staff to monitor sales, manage customer orders, simulate checkout pricing, track inventory thresholds, review operational analytics, and export business reports.

## Features

- **Overview Dashboard (`/`)**: Store KPIs, daily revenue trend, order status distribution, recent orders, low-stock alerts, and activity feed.
- **Order Management (`/orders`)**: Searchable, filterable, paginated order table with order detail inspection.
- **Checkout Simulator (`/checkout`)**: Interactive pricing calculator supporting product selection, coupon codes (`SAVE10`, `SAVE15`, `WELCOME5`), tax rates, and shipping charges.
- **Inventory Management (`/inventory`)**: Stock level monitoring grouped by Critical Stock, Low Stock, and In Stock with quick restock actions.
- **Operational Analytics (`/analytics`)**: Date-range revenue, order volume, conversion rate, average order value, and category sales breakdown.
- **Business Tools (`/tools`)**: Invoice report downloads, product catalogue search, shipping formula preview, and saved workspace layout import.
- **Integration Settings (`/settings/integrations`)**: Webhook endpoint status monitoring and signature verification checks.

## Technology Stack

- **Backend**: Python 3.11+, FastAPI, SQLAlchemy 2.0, SQLite, Pydantic v2, Uvicorn, Jinja2
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Testing**: pytest, FastAPI TestClient, isolated temporary SQLite databases
- **Static Analysis**: Semgrep (`.semgrep/rules.yml`)

## Installation

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Environment Configuration

| Variable | Description | Default |
|---|---|---|
| `DATABASE_URL` | SQLAlchemy database connection string | `sqlite:///./data/meridian.db` |
| `MERIDIAN_WEBHOOK_SECRET` | HMAC-SHA256 secret used for webhook verification | Unset (configured per environment) |

## Database Setup & Seed Data

Initialize the SQLite database and load the deterministic demonstration dataset:

```bash
python -m scripts.seed_demo_data
```

Re-running `python -m scripts.seed_demo_data` resets the local database and sample export files back to the original baseline state.

## Running the Application

```bash
uvicorn app.main:app --reload --port 8000
```

Open `http://127.0.0.1:8000` in your browser.

## Running Tests

Run the baseline smoke tests:

```bash
pytest tests/smoke/
```

Run functional and security test suites:

```bash
pytest tests/functional/
pytest tests/security/
```

## Static Analysis

Run Semgrep with the project ruleset:

```bash
semgrep --config .semgrep/rules.yml --json -o semgrep-results.json app/
```

## API Overview

- `GET /health` — Service health check
- `GET /api/orders` — Paginated and filtered order list
- `GET /api/orders/{order_id}` — Single order details
- `POST /api/checkout/calculate` — Checkout pricing calculation
- `GET /api/inventory` — Inventory list with stock status
- `POST /api/inventory/{product_id}/restock` — Add stock units to a product
- `GET /api/analytics` — Aggregated analytics for a date range
- `GET /api/exports` & `GET /api/exports/download` — List and download invoice exports
- `GET /api/search/products` — Search product catalogue
- `POST /api/tools/formula-preview` — Preview shipping formula calculation
- `POST /api/profiles/import` — Import saved workspace configuration
- `GET /api/integrations` & `POST /api/integrations/verify` — Integration status and webhook signature verification
