"""Deterministic demonstration seed data for Meridian Retail Console."""
from datetime import date, datetime, timedelta
from pathlib import Path
from sqlalchemy.orm import Session

from app.database import SessionLocal, init_db
from app.models import (
    ActivityLog,
    AnalyticsDaily,
    IntegrationSetting,
    Order,
    Product,
)

BASE_DIR = Path(__file__).resolve().parent.parent
EXPORTS_DIR = BASE_DIR / "data" / "exports"
SAMPLES_DIR = BASE_DIR / "data" / "samples"


PRODUCTS_DATA = [
    ("MRC-1001", "Wireless Barcode Scanner", "Electronics", 149.00, 18, 2, 5, "Northstar Hardware"),
    ("MRC-1002", "Thermal Receipt Printer", "Electronics", 229.00, 5, 0, 5, "Northstar Hardware"),
    ("MRC-1003", "Ceramic Pour-Over Kettle", "Kitchen", 68.00, 2, 0, 5, "Hearth & Craft"),
    ("MRC-1004", "Merino Crewneck Sweater", "Apparel", 94.00, 0, 0, 4, "LoomWorks Textile"),
    ("MRC-1005", "Canvas Utility Apron", "Apparel", 42.00, 14, 3, 6, "LoomWorks Textile"),
    ("MRC-1006", "LeatherPOS Card Stand", "Accessories", 39.00, 7, 2, 5, "Vanguard Retail Supply"),
    ("MRC-1007", "Running Court Sneakers", "Footwear", 118.00, 22, 4, 8, "Stride Co."),
    ("MRC-1008", "Stainless Insulated Tumbler", "Home Goods", 34.00, 30, 5, 10, "Hearth & Craft"),
    ("MRC-1009", "Archival Dot-Grid Notebook", "Stationery", 18.50, 4, 0, 6, "Paperline Press"),
    ("MRC-1010", "Essential Cedar Diffuser", "Wellness", 56.00, 11, 1, 5, "Botanica Studio"),
    ("MRC-1011", "Bamboo Display Tray", "Home Goods", 45.00, 6, 0, 6, "Vanguard Retail Supply"),
    ("MRC-1012", "Countertop Cash Drawer", "Electronics", 185.00, 1, 1, 4, "Northstar Hardware"),
    ("MRC-1013", "Brass Desk Pen Set", "Stationery", 52.00, 16, 0, 5, "Paperline Press"),
    ("MRC-1014", "Wool Felt Insoles", "Footwear", 24.00, 9, 2, 7, "Stride Co."),
]

ORDERS_DATA = [
    ("ORD-1024", "Clara Vance", "clara.vance@example.com", date(2026, 11, 14), 412.50, "Paid", "Delivered", 3),
    ("ORD-1023", "Julian Mercer", "julian.mercer@example.com", date(2026, 11, 14), 189.00, "Paid", "Shipped", 2),
    ("ORD-1022", "Nadia Chen", "nadia.chen@example.com", date(2026, 11, 13), 540.00, "Paid", "Processing", 4),
    ("ORD-1021", "Marcus Thorne", "marcus.thorne@example.com", date(2026, 11, 13), 94.00, "Pending", "Pending", 1),
    ("ORD-1020", "Elena Rostova", "elena.rostova@example.com", date(2026, 11, 12), 278.00, "Paid", "Delivered", 2),
    ("ORD-1019", "Devon Brooks", "devon.brooks@example.com", date(2026, 11, 12), 149.00, "Refunded", "Cancelled", 1),
    ("ORD-1018", "Priya Nair", "priya.nair@example.com", date(2026, 11, 11), 625.00, "Paid", "Delivered", 5),
    ("ORD-1017", "Owen Gallagher", "owen.gallagher@example.com", date(2026, 11, 11), 118.00, "Paid", "Shipped", 1),
    ("ORD-1016", "Hannah Kim", "hannah.kim@example.com", date(2026, 11, 10), 334.00, "Paid", "Processing", 3),
    ("ORD-1015", "Lucas Meyer", "lucas.meyer@example.com", date(2026, 11, 10), 76.50, "Pending", "Pending", 2),
    ("ORD-1014", "Sofia Alvarez", "sofia.alvarez@example.com", date(2026, 11, 9), 495.00, "Paid", "Delivered", 4),
    ("ORD-1013", "Arthur Pendelton", "arthur.p@example.com", date(2026, 11, 9), 229.00, "Paid", "Shipped", 1),
    ("ORD-1012", "Maya Lin", "maya.lin@example.com", date(2026, 11, 8), 162.00, "Paid", "Delivered", 2),
    ("ORD-1011", "Liam O'Connor", "liam.oconnor@example.com", date(2026, 11, 8), 88.00, "Refunded", "Cancelled", 1),
    ("ORD-1010", "Chloe Bennett", "chloe.bennett@example.com", date(2026, 11, 7), 310.00, "Paid", "Delivered", 3),
    ("ORD-1009", "Ethan Morales", "ethan.morales@example.com", date(2026, 11, 7), 145.00, "Paid", "Processing", 2),
    ("ORD-1008", "Zoe Takahashi", "zoe.t@example.com", date(2026, 11, 6), 520.00, "Paid", "Delivered", 4),
    ("ORD-1007", "Noah Sterling", "noah.sterling@example.com", date(2026, 11, 6), 68.00, "Pending", "Pending", 1),
    ("ORD-1006", "Amara Okafor", "amara.okafor@example.com", date(2026, 11, 5), 264.00, "Paid", "Shipped", 2),
    ("ORD-1005", "Victor Hale", "victor.hale@example.com", date(2026, 11, 5), 390.00, "Paid", "Delivered", 3),
    ("ORD-1004", "Grace Holloway", "grace.h@example.com", date(2026, 11, 4), 112.00, "Paid", "Delivered", 2),
    ("ORD-1003", "Samuel Park", "samuel.park@example.com", date(2026, 11, 4), 455.00, "Paid", "Shipped", 4),
]

ANALYTICS_CATEGORIES = [
    ("Electronics", 1420.0, 6),
    ("Apparel", 890.0, 5),
    ("Home Goods", 640.0, 4),
    ("Footwear", 780.0, 4),
    ("Kitchen", 510.0, 3),
    ("Accessories", 320.0, 3),
    ("Stationery", 210.0, 2),
    ("Wellness", 380.0, 3),
]


def ensure_sample_files():
    """Create sample invoice exports and sibling sample files."""
    EXPORTS_DIR.mkdir(parents=True, exist_ok=True)
    SAMPLES_DIR.mkdir(parents=True, exist_ok=True)

    invoices = {
        "INV-2026-1001.txt": (
            "MERIDIAN RETAIL CONSOLE - INVOICE\n"
            "Invoice: INV-2026-1001\nOrder: ORD-1024\nCustomer: Clara Vance\n"
            "Date: 2026-11-14\nSubtotal: $392.86\nTax (5%): $19.64\nTotal: $412.50\nStatus: Paid\n"
        ),
        "INV-2026-1002.txt": (
            "MERIDIAN RETAIL CONSOLE - INVOICE\n"
            "Invoice: INV-2026-1002\nOrder: ORD-1023\nCustomer: Julian Mercer\n"
            "Date: 2026-11-14\nSubtotal: $180.00\nTax (5%): $9.00\nTotal: $189.00\nStatus: Paid\n"
        ),
        "INV-2026-1003.txt": (
            "MERIDIAN RETAIL CONSOLE - INVOICE\n"
            "Invoice: INV-2026-1003\nOrder: ORD-1022\nCustomer: Nadia Chen\n"
            "Date: 2026-11-13\nSubtotal: $514.29\nTax (5%): $25.71\nTotal: $540.00\nStatus: Paid\n"
        ),
        "INV-2026-1004.txt": (
            "MERIDIAN RETAIL CONSOLE - INVOICE\n"
            "Invoice: INV-2026-1004\nOrder: ORD-1020\nCustomer: Elena Rostova\n"
            "Date: 2026-11-12\nSubtotal: $264.76\nTax (5%): $13.24\nTotal: $278.00\nStatus: Paid\n"
        ),
        "INV-2026-1005.txt": (
            "MERIDIAN RETAIL CONSOLE - INVOICE\n"
            "Invoice: INV-2026-1005\nOrder: ORD-1018\nCustomer: Priya Nair\n"
            "Date: 2026-11-11\nSubtotal: $595.24\nTax (5%): $29.76\nTotal: $625.00\nStatus: Paid\n"
        ),
    }
    for filename, content in invoices.items():
        (EXPORTS_DIR / filename).write_text(content, encoding="utf-8")

    (SAMPLES_DIR / "internal_marker.txt").write_text(
        "MERIDIAN-INTERNAL-SAMPLE-MARKER\nNon-export configuration reference.\n",
        encoding="utf-8",
    )
    (SAMPLES_DIR / "workspace_default.json").write_text(
        '{"theme": "light", "sidebar_collapsed": false, "dashboard_layout": "grid", '
        '"visible_widgets": ["revenue", "orders", "inventory"], "table_page_size": 5}\n',
        encoding="utf-8",
    )


def seed_database(db: Session, reset: bool = False):
    """Populate database with deterministic retail operations data."""
    if reset:
        db.query(ActivityLog).delete()
        db.query(AnalyticsDaily).delete()
        db.query(IntegrationSetting).delete()
        db.query(Order).delete()
        db.query(Product).delete()
        db.commit()

    if db.query(Product).count() == 0:
        for sku, name, cat, price, avail, res, thresh, supplier in PRODUCTS_DATA:
            db.add(
                Product(
                    sku=sku,
                    name=name,
                    category=cat,
                    price=price,
                    available_qty=avail,
                    reserved_qty=res,
                    reorder_threshold=thresh,
                    supplier=supplier,
                )
            )

    if db.query(Order).count() == 0:
        for num, cname, email, odate, total, pay, fulf, items in ORDERS_DATA:
            db.add(
                Order(
                    order_number=num,
                    customer_name=cname,
                    customer_email=email,
                    order_date=odate,
                    total_amount=total,
                    payment_status=pay,
                    fulfilment_status=fulf,
                    items_count=items,
                )
            )

    if db.query(AnalyticsDaily).count() == 0:
        start = date(2026, 11, 1)
        for day_offset in range(14):
            current_day = start + timedelta(days=day_offset)
            factor = 0.85 + (day_offset % 5) * 0.1
            for cat, base_rev, base_ord in ANALYTICS_CATEGORIES:
                rev = round((base_rev / 7.0) * factor, 2)
                ords = max(1, round((base_ord / 3.0) * factor))
                visits = ords * 18 + (day_offset * 3)
                db.add(
                    AnalyticsDaily(
                        date=current_day,
                        category=cat,
                        revenue=rev,
                        orders_count=ords,
                        visits=visits,
                    )
                )

    if db.query(ActivityLog).count() == 0:
        logs = [
            (datetime(2026, 11, 14, 16, 45), "Maya R.", "Order Fulfilled", "Marked ORD-1024 as Delivered", "orders"),
            (datetime(2026, 11, 14, 15, 20), "System", "Low Stock Alert", "Ceramic Pour-Over Kettle below threshold", "inventory"),
            (datetime(2026, 11, 14, 14, 10), "Alex K.", "Export Generated", "Downloaded invoice INV-2026-1001.txt", "exports"),
            (datetime(2026, 11, 14, 11, 30), "Maya R.", "Webhook Verified", "Fulfilment Sync endpoint checked", "integrations"),
            (datetime(2026, 11, 13, 18, 5), "System", "Order Created", "New order ORD-1022 from Nadia Chen", "orders"),
        ]
        for ts, actor, action, details, cat in logs:
            db.add(ActivityLog(timestamp=ts, actor=actor, action=action, details=details, category=cat))

    if db.query(IntegrationSetting).count() == 0:
        integrations = [
            ("Fulfilment Sync Webhook", "ShipGrid", "https://hooks.meridian.local/v1/fulfilment", "Connected", True, "2026-11-14 16:30 UTC"),
            ("Payment Reconciliation", "PayLedger", "https://hooks.meridian.local/v1/payments", "Connected", True, "2026-11-14 16:15 UTC"),
            ("Inventory Replenishment", "SupplyPulse", "https://hooks.meridian.local/v1/inventory", "Standby", False, "2026-11-14 12:00 UTC"),
        ]
        for name, provider, url, status, verified, checked in integrations:
            db.add(
                IntegrationSetting(
                    name=name,
                    provider=provider,
                    endpoint_url=url,
                    status=status,
                    signature_verified=verified,
                    last_checked=checked,
                )
            )

    db.commit()


def main():
    init_db()
    ensure_sample_files()
    db = SessionLocal()
    try:
        seed_database(db, reset=True)
        print("Meridian Retail Console database seeded successfully.")
    finally:
        db.close()


if __name__ == "__main__":
    main()
