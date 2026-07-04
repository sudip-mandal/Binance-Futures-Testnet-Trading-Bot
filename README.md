# Binance USDT-M Futures Testnet Trading Bot

A clean, modular Python CLI application to execute MARKET and LIMIT orders on the Binance USDT-M Futures Testnet.

## Features
- Execute MARKET and LIMIT orders for BUY and SELL sides.
- Robust validation including Binance API precision checks (`LOT_SIZE` and `PRICE_FILTER`) using `Decimal`.
- Clean, centralized configuration and structured logging.
- Beautiful, formatted console output utilizing the `rich` library (with graceful fallback).
- Written in Python 3.11+.

## Requirements
- Python 3.11+
- Binance Futures Testnet Account
- API Keys generated for Testnet

## Installation
1. Clone this repository.
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your Binance Testnet API_KEY and API_SECRET
   ```

## Assumptions
- The Testnet account is already activated.
- API Keys are already generated and active.
- Futures trading is enabled on the Testnet account.
- An active internet connection is available.

## Example Commands

### Place a Market Order
```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Place a Limit Order
```bash
python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 95000
```

## Logs
Execution logs, including timestamps, response times, and order statuses, are saved to `logs/trading.log`.
