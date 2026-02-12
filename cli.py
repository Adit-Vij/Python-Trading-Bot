import argparse
import logging

from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.logging_config import setup_logger


def main():

    setup_logger()

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--qty", type=float, required=True, help="Order quantity")
    parser.add_argument("--price", type=float, help="Limit price")
    parser.add_argument("--stop", type=float, help="Stop price (for STOP_LIMIT)")

    args = parser.parse_args()

    try:
        # Normalize input
        symbol = args.symbol.upper()
        side = args.side.upper()
        order_type = args.type.upper()

        # Validation
        validate_symbol(symbol)
        validate_side(side)
        validate_order_type(order_type)
        validate_quantity(args.qty)
        validate_price(args.price, order_type, args.stop)


        # Initialize client + manager
        client = BinanceClient()
        manager = OrderManager(client)

        print("\n=== Order Request ===")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {args.qty}")
        print(f"Price: {args.price}")

        response = manager.create_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=args.qty,
            price=args.price,
            stop_price=args.stop
        )

        print("\n=== Order Response ===")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Avg Price: {response.get('avgPrice')}")

        print("\nOrder placed successfully.")

    except Exception as e:
        logging.exception("Execution failed")
        print(f"\nERROR: {e}")


if __name__ == "__main__":
    main()
