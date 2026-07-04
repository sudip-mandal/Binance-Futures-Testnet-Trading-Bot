import sys
import argparse
from .config import load_config, ConfigurationError
from .logger import setup_logger, get_logger
from .client import BinanceClient, APIError, NetworkError
from .validators import validate_order_args, ValidationError
from .orders import execute_order
from .formatter import print_order_summary, print_success, print_error

def main():
    logger = setup_logger()
    
    parser = argparse.ArgumentParser(description="Binance USDT-M Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True, help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order side (BUY or SELL)")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"], help="Order type (MARKET or LIMIT)")
    parser.add_argument("--quantity", required=True, help="Amount to trade")
    parser.add_argument("--price", help="Price for LIMIT orders (ignored for MARKET)")
    
    args_namespace = parser.parse_args()
    args_dict = vars(args_namespace)
    
    try:
        config = load_config()
    except ConfigurationError as e:
        logger.error(str(e))
        print_error(str(e))
        sys.exit(1)

    client_wrapper = BinanceClient(config["API_KEY"], config["API_SECRET"])
    
    try:
        # Fetch exchange filters for the specific symbol
        filters = client_wrapper.get_symbol_filters(args_dict["symbol"])
    except (APIError, NetworkError) as e:
        logger.error(f"Failed to fetch exchange info: {str(e)}")
        print_error(str(e))
        # Wait, if this fails due to API or Network, we should use exit code 2 or 3
        exit_code = 3 if isinstance(e, NetworkError) else 2
        sys.exit(exit_code)

    try:
        # Validate arguments and apply precision rules
        order_request = validate_order_args(args_dict, filters)
        print_order_summary(order_request)
        
        logger.info(f"ReqID: N/A | Placing {order_request.side.value} {order_request.order_type.value} for {order_request.quantity} {order_request.symbol}")
        
        # Execute order
        response = execute_order(order_request, client_wrapper)
        
        # Success output
        logger.info(f"ReqID: N/A | Success | Executed Qty: {response.executed_qty} | Time: {response.execution_time_ms:.2f} ms")
        print_success(response)
        sys.exit(0)
        
    except ValidationError as e:
        logger.warning(f"Validation Error: {str(e)}")
        print_error(str(e))
        sys.exit(1)
    except APIError as e:
        logger.error(f"API Error: {str(e)}")
        print_error(str(e))
        sys.exit(2)
    except NetworkError as e:
        logger.error(f"Network Error: {str(e)}")
        print_error(str(e))
        sys.exit(3)
    except Exception as e:
        logger.critical(f"Unhandled Exception: {str(e)}", exc_info=True)
        print_error(f"Unexpected error occurred. Check logs.")
        sys.exit(1)

if __name__ == "__main__":
    main()
