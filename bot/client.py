import os
import requests
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from .logging_config import setup_logger

class BinanceClient:
    """A wrapper for the Binance Futures Testnet client."""

    def __init__(self):
        """Initializes the Binance client using environment variables."""
        self.logger = setup_logger("client")
        
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")
        
        if not api_key or not api_secret:
            raise EnvironmentError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in the environment.")
            
        self.client = Client(api_key, api_secret, testnet=True)
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
        
    def place_order(self, **kwargs) -> dict:
        """Sends a futures order to Binance and handles standard exceptions."""
        self.logger.debug(f"Placing order with parameters: {kwargs}")
        try:
            response = self.client.futures_create_order(**kwargs)
            self.logger.debug(f"Raw API response: {response}")
            return response
        except BinanceAPIException as e:
            self.logger.error(f"Binance API Exception | Code: {e.status_code} | Msg: {e.message}")
            raise
        except BinanceRequestException as e:
            self.logger.error(f"Binance Request Exception | {str(e)}")
            raise
        except requests.exceptions.ConnectionError as e:
            self.logger.error("Network error while connecting to Binance API.")
            raise
        except requests.exceptions.Timeout as e:
            self.logger.error("Request timed out while connecting to Binance API.")
            raise
        except Exception as e:
            self.logger.critical(f"Unexpected critical error: {str(e)}", exc_info=True)
            raise
