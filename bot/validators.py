from decimal import Decimal, InvalidOperation
from .models import OrderRequest, OrderSide, OrderType

class ValidationError(Exception):
    pass

def _parse_decimal(value, name: str) -> Decimal:
    try:
        return Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        raise ValidationError(f"{name} must be a valid number.")

def validate_order_args(args: dict, filters: dict) -> OrderRequest:
    symbol = str(args.get("symbol", "")).upper()
    if not symbol.isalnum() or len(symbol) < 3:
        raise ValidationError("Invalid symbol format.")
        
    side_str = str(args.get("side", "")).upper()
    if side_str not in [OrderSide.BUY.value, OrderSide.SELL.value]:
        raise ValidationError("Side must be exactly 'BUY' or 'SELL'.")
    side = OrderSide(side_str)
    
    type_str = str(args.get("type", "")).upper()
    if type_str not in [OrderType.MARKET.value, OrderType.LIMIT.value]:
        raise ValidationError("Order type must be 'MARKET' or 'LIMIT'.")
    order_type = OrderType(type_str)
    
    qty = _parse_decimal(args.get("quantity"), "Quantity")
    if qty <= 0:
        raise ValidationError("Quantity must be greater than 0.")
        
    # Check LOT_SIZE filter
    lot_size_filter = filters.get("LOT_SIZE", {})
    step_size_str = lot_size_filter.get("stepSize")
    if step_size_str:
        step_size = Decimal(step_size_str)
        # Verify qty is a multiple of step_size
        if step_size > 0 and (qty % step_size) != Decimal("0"):
            raise ValidationError(f"Quantity must respect step size of {step_size}.")

    price = None
    if order_type == OrderType.LIMIT:
        raw_price = args.get("price")
        if not raw_price:
            raise ValidationError("Price is required for LIMIT orders.")
        price = _parse_decimal(raw_price, "Price")
        if price <= 0:
            raise ValidationError("Price must be greater than 0.")
            
        # Check PRICE_FILTER
        price_filter = filters.get("PRICE_FILTER", {})
        tick_size_str = price_filter.get("tickSize")
        if tick_size_str:
            tick_size = Decimal(tick_size_str)
            if tick_size > 0 and (price % tick_size) != Decimal("0"):
                raise ValidationError(f"Price must respect tick size of {tick_size}.")

    return OrderRequest(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=qty,
        price=price
    )
