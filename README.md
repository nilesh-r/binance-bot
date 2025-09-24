# [Nilesh Kumar] - Binance Bot (USDT-M Futures)

## Overview
CLI-based trading bot for Binance USDT-M Futures supporting core orders (Market, Limit) and demo advanced orders (Stop-Limit, Simulated OCO, TWAP, Grid). Includes validation and structured logging.

## Requirements
- Python 3.9+
- `pip install python-binance`
- Environment variables:
  - `BINANCE_API_KEY`
  - `BINANCE_API_SECRET`
- Optional: set `BOT_LOG_FILE` to control log filename.

## Install
```bash
python -m venv venv
source venv/bin/activate
pip install python-binance
