import os
import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException

logger = logging.getLogger(__name__)

class BinanceClient:
    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")
        if not api_key or not api_secret:
            raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET environment variables are required")

        self.client = Client(api_key, api_secret, testnet=True)
        logger.info("BinanceClient initialized on Futures Testnet")

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float | None = None):
        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
        }
        if order_type.upper() == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders")
            params["price"] = price
            params["timeInForce"] = "GTC"

        logger.info(f"Placing order: {params}")

        try:
            order = self.client.futures_create_order(**params)
            logger.info(f"Order placed successfully: orderId={order.get('orderId')}")
            return order
        except (BinanceAPIException, BinanceOrderException) as e:
            logger.error(f"Binance API error: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            raise