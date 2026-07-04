import time
from decimal import Decimal
from binance.exceptions import BinanceAPIException, BinanceRequestException
from .models import OrderRequest, OrderResponse, OrderType
from .client import BinanceClient, APIError, NetworkError
from .logger import get_logger

logger = get_logger()

def execute_order(request: OrderRequest, client_wrapper: BinanceClient) -> OrderResponse:
    client = client_wrapper.get_raw_client()
    start_time = time.time()
    
    try:
        if request.order_type == OrderType.MARKET:
            res = client.futures_create_order(
                symbol=request.symbol,
                side=request.side.value,
                type=request.order_type.value,
                quantity=float(request.quantity)
            )
        elif request.order_type == OrderType.LIMIT:
            res = client.futures_create_order(
                symbol=request.symbol,
                side=request.side.value,
                type=request.order_type.value,
                quantity=float(request.quantity),
                price=float(request.price),
                timeInForce='GTC'
            )
        else:
            raise ValueError("Unsupported order type")
            
        execution_time_ms = (time.time() - start_time) * 1000
        
        # Parse response
        order_id = str(res.get("orderId"))
        status = res.get("status", "UNKNOWN")
        executed_qty = Decimal(res.get("executedQty", "0"))
        
        # Market orders may initially return NEW with 0 executed quantity
        if request.order_type == OrderType.MARKET and status == "NEW" and executed_qty == Decimal("0"):
            time.sleep(0.5)
            try:
                fetched_order = client.futures_get_order(symbol=request.symbol, orderId=order_id)
                status = fetched_order.get("status", status)
                executed_qty = Decimal(fetched_order.get("executedQty", str(executed_qty)))
                res = fetched_order
            except Exception:
                pass # Fallback to initial response

        # average price might not be immediately available depending on execution mode, fallback to price
        avg_price_str = res.get("avgPrice", "0")
        if avg_price_str == "0.00000" and request.price:
            avg_price_str = str(request.price)
        average_price = Decimal(avg_price_str)
        
        return OrderResponse(
            order_id=order_id,
            status=status,
            executed_qty=executed_qty,
            average_price=average_price,
            execution_time_ms=execution_time_ms,
            raw_response=res
        )
            
    except BinanceAPIException as e:
        # e.g., -1021 for timestamp outside recvWindow
        raise APIError(f"Binance API Error: {e.message} (Code: {e.code})")
    except BinanceRequestException as e:
        raise NetworkError(f"Network error: {str(e)}")
    except Exception as e:
        raise APIError(f"Unexpected error: {str(e)}")
