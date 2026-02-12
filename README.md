# Binance Futures Testnet Trading Bot

A lightweight Python CLI application for placing orders on Binance
Futures Testnet (USDT-M).\
Supports Market, Limit, and Stop orders with structured logging,
validation, and clean error handling.

------------------------------------------------------------------------

## Features

-   Place orders on Binance USDT-M Futures Testnet
-   Supported order types: MARKET, LIMIT, STOP
-   BUY and SELL supported
-   Command-line interface
-   Input validation
-   Structured logging
-   Friendly error handling

------------------------------------------------------------------------

## Project Structure

trading_bot/ 
  - bot/
  - logs/
  - cli.py
  - requirements.txt
  - README.md

------------------------------------------------------------------------

## Prerequisites

-   Python 3.8+
-   Binance account
-   Futures Testnet enabled
-   API Keys

Testnet URL: https://testnet.binancefuture.com

------------------------------------------------------------------------

## Setup

### Create Virtual Environment

macOS/Linux:

```python3 -m venv venv source venv/bin/activate```

Windows:

```python -m venv venv```
```venv\Scripts\activate```

------------------------------------------------------------------------

### Install Dependencies

```pip install -r requirements.txt```

------------------------------------------------------------------------

### Configure API Keys

Create .env file:

```BINANCE_API_KEY=your_key BINANCE_API_SECRET=your_secret```

------------------------------------------------------------------------

## Usage

```python cli.py [OPTIONS]```

------------------------------------------------------------------------

## CLI Arguments

| Argument | Required | Description | Example |
|----------|----------|-------------|---------|
| `--symbol` | Yes | Trading pair (USDT-M Futures symbol) | `BTCUSDT` |
| `--side` | Yes | Order side (`BUY` or `SELL`) | `BUY` |
| `--type` | Yes | Order type (`MARKET`, `LIMIT`, `STOP`) | `LIMIT` |
| `--qty` | Yes | Order quantity | `0.01` |
| `--price` | Conditional | Limit price (required for `LIMIT` and `STOP`) | `200000` |
| `--stop` | Conditional | Stop trigger price (required for `STOP`) | `195000` |

### Notes

- `--price` is mandatory for `LIMIT` and `STOP` orders.
- `--stop` is mandatory for `STOP` orders.
- Quantity and price must follow Binance precision rules.
- Orders below minimum notional (100 USDT) are rejected.
------------------------------------------------------------------------

## Examples

### Market Order

```python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.01```

### Limit Order

```python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.01```
```--price 200000```

### Stop Order

```python cli.py --symbol BTCUSDT --side SELL --type STOP --qty 0.01```
```--price 90000 --stop 95000```

------------------------------------------------------------------------

## Logging

Logs stored in:

```logs/trading_bot.log```

Includes API requests, responses, and errors.

------------------------------------------------------------------------

## Error Handling

Common errors mapped to friendly messages, example:

-   ```-4164 Minimum notional```
-   ```-1111 Precision error```
-   ```-2019 Insufficient margin```
-   ```-2021 Immediate trigger```

------------------------------------------------------------------------

## Architecture

-  ```cli.py```: User interface
-   ```client.py```: Binance API
-   ```orders.py```: Order logic
-   ```validators.py```: Validation

------------------------------------------------------------------------

## Assumptions

-   Testnet account active
-   Sufficient balance
-   Valid quantities

------------------------------------------------------------------------

## License

For technical evaluation only.
