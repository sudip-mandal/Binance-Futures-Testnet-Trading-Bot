import os
from dotenv import load_dotenv

class ConfigurationError(Exception):
    pass

def load_config():
    load_dotenv()
    
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    if not api_key or not api_secret:
        raise ConfigurationError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in .env")
        
    return {
        "API_KEY": api_key,
        "API_SECRET": api_secret,
        "BASE_URL": "https://testnet.binancefuture.com"
    }
