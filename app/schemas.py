from datetime import date
from typing import Dict, List, Optional
from pydantic import BaseModel, Field


class CheckoutRequest(BaseModel):
    subtotal: float = Field(..., ge=0)
    coupon_code: Optional[str] = ""
    tax_rate: float = Field(5.0, ge=0, le=100)
    shipping: float = Field(0.0, ge=0)


class CheckoutResponse(BaseModel):
    subtotal: float
    coupon_code: str
    discount_percent: float
    discount_amount: float
    taxable_amount: float
    tax_rate: float
    tax_amount: float
    shipping: float
    final_total: float


class OrderOut(BaseModel):
    id: int
    order_number: str
    customer_name: str
    customer_email: str
    order_date: date
    total_amount: float
    payment_status: str
    fulfilment_status: str
    items_count: int

    model_config = {"from_attributes": True}


class PaginatedOrdersResponse(BaseModel):
    items: List[OrderOut]
    total: int
    page: int
    page_size: int
    total_pages: int


class InventoryItemOut(BaseModel):
    id: int
    sku: str
    name: str
    category: str
    price: float
    available_qty: int
    reserved_qty: int
    net_available: int
    reorder_threshold: int
    supplier: str
    status: str


class RestockRequest(BaseModel):
    quantity: int = Field(..., gt=0, le=10000)


class AnalyticsSummary(BaseModel):
    start_date: date
    end_date: date
    total_revenue: float
    orders_processed: int
    conversion_rate: float
    average_order_value: float
    is_empty: bool
    sales_by_category: Dict[str, float]
    daily_revenue: List[Dict[str, object]]


class FormulaRequest(BaseModel):
    formula: str = Field(..., min_length=1, max_length=200)
    subtotal: float = Field(1000.0, ge=0)


class FormulaResponse(BaseModel):
    formula: str
    subtotal: float
    shipping_cost: float


class WorkspaceProfile(BaseModel):
    theme: str = "light"
    sidebar_collapsed: bool = False
    dashboard_layout: str = "grid"
    visible_widgets: List[str] = Field(default_factory=lambda: ["revenue", "orders", "inventory"])
    table_page_size: int = Field(5, ge=5, le=100)


class WorkspaceImportRequest(BaseModel):
    payload: str


class WebhookVerifyRequest(BaseModel):
    payload: str
    signature: str
