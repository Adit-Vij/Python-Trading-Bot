import re


def validate_symbol(symbol):

    if not re.match(r"^[A-Z]{5,15}$", symbol):
        raise ValueError("Invalid symbol format (example: BTCUSDT)")


def validate_side(side):

    if side not in ("BUY", "SELL"):
        raise ValueError("Side must be BUY or SELL")


def validate_order_type(order_type):

    if order_type not in ("MARKET", "LIMIT", "STOP_LIMIT"):
        raise ValueError("Order type must be MARKET, LIMIT, or STOP_LIMIT")


def validate_quantity(quantity):

    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")


def validate_price(price, order_type, stop_price=None):

    if order_type in ("LIMIT", "STOP_LIMIT") and price is None:
        raise ValueError("LIMIT and STOP_LIMIT orders require price")

    if order_type == "STOP_LIMIT" and stop_price is None:
        raise ValueError("STOP_LIMIT orders require stop price")

    if price is not None and price <= 0:
        raise ValueError("Price must be > 0")

    if stop_price is not None and stop_price <= 0:
        raise ValueError("Stop price must be > 0")
