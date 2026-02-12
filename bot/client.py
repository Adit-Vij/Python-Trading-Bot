import os
import logging
from binance.client import Client
from dotenv import load_dotenv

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
            raise
