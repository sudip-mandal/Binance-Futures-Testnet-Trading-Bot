import logging
import os

def setup_logger():
    # Ensure logs directory exists
    os.makedirs("logs", exist_ok=True)
    
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.INFO)
    
    # Standard FileHandler
    file_handler = logging.FileHandler("logs/trading.log")
    file_handler.setLevel(logging.INFO)
    
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )
    file_handler.setFormatter(formatter)
    
    # Avoid adding multiple handlers if setup is called multiple times
    if not logger.handlers:
        logger.addHandler(file_handler)
        
    return logger

def get_logger():
    return logging.getLogger("trading_bot")
