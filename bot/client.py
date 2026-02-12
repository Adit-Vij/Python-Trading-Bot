import os
import logging
from binance.client import Client
from dotenv import load_dotenv

# Common Binance Futures error codes
ERROR_MAP = {
    -4164: "Order too small (minimum notional is 100 USDT)",
    -2019: "Insufficient margin/balance",
    -1116: "Invalid order type",
    -2021: "Order would immediately trigger",
    -1021: "Timestamp out of sync",
    -2015: "Invalid API key or permissions",
    -1121: "Invalid trading symbol",
    -1111: "Invalid quantity precision (check step size for this symbol)",

}

load_dotenv()

logger = logging.getLogger(__name__)


class BinanceClient:

    def __init__(self):

        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")

        if not self.api_key or not self.api_secret:
            raise ValueError("Missing API credentials in .env")

        self.client = Client(
            self.api_key,
            self.api_secret,
            testnet=True
        )

        # Futures Testnet URL
        self.client.FUTURES_URL = "https://testnet.binancefuture.com"

        logger.info("Binance client initialized")

    def place_order(self, **params):

        logger.info(f"Sending order: {params}")

        try:
            response = self.client.futures_create_order(**params)

            logger.info(f"Order response: {response}")

            return response

        except Exception as e:

            logger.exception("Binance API error")

            error_msg = str(e)
            friendly_msg = None

            for code, msg in ERROR_MAP.items():
                if f"code={code}" in error_msg:
                    friendly_msg = msg
                    break

            if friendly_msg:
                raise RuntimeError(f"Order rejected: {friendly_msg}")

            raise RuntimeError(f"Order failed: {error_msg}")

