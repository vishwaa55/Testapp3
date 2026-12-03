from datetime import date, datetime
from sqlalchemy import Boolean, Column, Date, DateTime, Float, Integer, String
from app.database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    sku = Column(String(32), unique=True, nullable=False, index=True)
    name = Column(String(120), nullable=False)
    category = Column(String(64), nullable=False)
    price = Column(Float, nullable=False)
    available_qty = Column(Integer, nullable=False, default=0)
    reserved_qty = Column(Integer, nullable=False, default=0)
    reorder_threshold = Column(Integer, nullable=False, default=5)
    supplier = Column(String(100), nullable=False)


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    order_number = Column(String(32), unique=True, nullable=False, index=True)
    customer_name = Column(String(100), nullable=False)
    customer_email = Column(String(120), nullable=False)
    order_date = Column(Date, nullable=False, index=True)
    total_amount = Column(Float, nullable=False)
    payment_status = Column(String(32), nullable=False)
    fulfilment_status = Column(String(32), nullable=False, index=True)
    items_count = Column(Integer, nullable=False, default=1)


class AnalyticsDaily(Base):
    __tablename__ = "analytics_daily"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, nullable=False, index=True)
    category = Column(String(64), nullable=False)
    revenue = Column(Float, nullable=False, default=0.0)
    orders_count = Column(Integer, nullable=False, default=0)
    visits = Column(Integer, nullable=False, default=0)


class ActivityLog(Base):
    __tablename__ = "activity_logs"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, nullable=False, default=datetime.utcnow)
    actor = Column(String(80), nullable=False)
    action = Column(String(120), nullable=False)
    details = Column(String(255), nullable=False)
    category = Column(String(32), nullable=False, default="operations")


class IntegrationSetting(Base):
    __tablename__ = "integration_settings"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    provider = Column(String(64), nullable=False)
    endpoint_url = Column(String(255), nullable=False)
    status = Column(String(32), nullable=False, default="Connected")
    signature_verified = Column(Boolean, nullable=False, default=True)
    last_checked = Column(String(64), nullable=False)
