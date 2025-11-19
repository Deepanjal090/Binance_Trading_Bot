# Binance Futures Testnet Trading Bot

This is a simple trading bot built in Python.

## Features
- Connects to Binance Futures Testnet
- Places MARKET and LIMIT orders
- Buy/Sell support
- Command-line interface
- Logging of all API calls
- Secure API key handling using .env

## Run Example

Market Buy:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Limit Sell:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 62000
