from bot.client import BinanceClient
from bot.logging_config import setup_logger

setup_logger()

client = BinanceClient()

print("Client initialized successfully")
