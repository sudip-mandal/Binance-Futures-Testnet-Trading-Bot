from enum import Enum
from dataclasses import dataclass
from decimal import Decimal
from typing import Optional

class OrderSide(str, Enum):
    BUY = "BUY"
    SELL = "SELL"

class OrderType(str, Enum):
    MARKET = "MARKET"
    LIMIT = "LIMIT"

@dataclass
class OrderRequest:
    symbol: str
    side: OrderSide
    order_type: OrderType
    quantity: Decimal
    price: Optional[Decimal] = None

@dataclass
class OrderResponse:
    order_id: str
    status: str
    executed_qty: Decimal
    average_price: Decimal
    execution_time_ms: float
    raw_response: dict
