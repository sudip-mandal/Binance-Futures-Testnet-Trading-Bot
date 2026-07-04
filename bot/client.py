from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

class NetworkError(Exception):
    pass

class APIError(Exception):
    pass

class BinanceClient:
    def __init__(self, api_key: str, api_secret: str):
        self.client = Client(api_key, api_secret, testnet=True)
        # Note: recvWindow is 5000ms by default in python-binance

    def get_symbol_filters(self, symbol: str) -> dict:
        try:
            info = self.client.futures_exchange_info()
            for s in info['symbols']:
                if s['symbol'] == symbol:
                    filters = {f['filterType']: f for f in s['filters']}
                    return filters
            raise APIError(f"Symbol {symbol} not found on the exchange.")
        except BinanceAPIException as e:
            raise APIError(f"Binance API Error: {e.message} (Code: {e.code})")
        except BinanceRequestException as e:
            raise NetworkError(f"Network error while fetching exchange info: {str(e)}")
        except Exception as e:
            raise NetworkError(f"Unexpected error: {str(e)}")

    def get_raw_client(self) -> Client:
        return self.client
