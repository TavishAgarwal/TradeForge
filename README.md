# Binance Futures Testnet Trading Bot

## Prerequisites
- Python 3.8+
- Binance Futures Testnet account
- API Key and Secret from: https://testnet.binancefuture.com

## Setup

1. **Clone or unzip the repository:**
   ```bash
   git clone <repository_url> trading_bot
   cd trading_bot
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Or on Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and add your real API keys from the Binance Futures Testnet.

## How to Run

### Market Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Limit Order
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 95000
```

### Stop-Market Order (Bonus)
```bash
python cli.py --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.01 --stop-price 90000
```

## Log File
All activity is logged to `trading_bot.log` in the project root. This file uses a rotating mechanism (up to 5MB, keeping 3 backups).

## Assumptions
1. We assume the system clocks are adequately synchronized with global NTP servers, as Binance API endpoints require precise timings and may reject requests with outdated timestamps.
2. The user has explicitly enabled Futures trading for their provided Testnet API keys on Binance Testnet.
3. Quantities, prices, and stop prices defined via CLI represent reasonable sizes that respect Binance's lot size and tick size filters (e.g. valid precision limits per asset, which validate to decimals correctly via the validators file up to 2-3 places).
