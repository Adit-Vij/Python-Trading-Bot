import re


def validate_symbol(symbol):

    if not re.match(r"^[A-Z]{5,15}$", symbol):
        raise ValueError("Invalid symbol format (example: BTCUSDT)")


def validate_side(side):

    if side not in ("BUY", "SELL"):
        raise ValueError("Side must be BUY or SELL")


def validate_order_type(order_type):

    if order_type not in ("MARKET", "LIMIT"):
        raise ValueError("Order type must be MARKET or LIMIT")


def validate_quantity(quantity):

    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")


def validate_price(price, order_type):

    if order_type == "LIMIT" and price is None:
        raise ValueError("LIMIT orders require price")

    if price is not None and price <= 0:
        raise ValueError("Price must be greater than 0")
