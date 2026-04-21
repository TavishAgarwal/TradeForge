from .client import BinanceClient
from .logging_config import setup_logger

logger = setup_logger("orders")
client = BinanceClient()

def place_market_order(symbol: str, side: str, quantity: float) -> dict:
    """Places a MARKET order and returns the details."""
    logger.info(f"Placing MARKET {side} order | symbol={symbol} | qty={quantity}")
    try:
        response = client.place_order(symbol=symbol, side=side, type="MARKET", quantity=quantity)
        result = {
            "orderId": response.get("orderId"),
            "status": response.get("status"),
            "executedQty": response.get("executedQty"),
            "avgPrice": response.get("avgPrice"),
            "raw": response
        }
        logger.info(f"Order success: {result}")
        return result
    except Exception as e:
        logger.error(f"Error placing MARKET order: {str(e)}", exc_info=True)
        raise

def place_limit_order(symbol: str, side: str, quantity: float, price: float) -> dict:
    """Places a LIMIT order and returns the details."""
    logger.info(f"Placing LIMIT {side} order | symbol={symbol} | qty={quantity} | price={price}")
    try:
        response = client.place_order(
            symbol=symbol, side=side, type="LIMIT", quantity=quantity, price=price, timeInForce="GTC"
        )
        result = {
            "orderId": response.get("orderId"),
            "status": response.get("status"),
            "executedQty": response.get("executedQty"),
            "avgPrice": response.get("avgPrice"),
            "raw": response
        }
        logger.info(f"Order success: {result}")
        return result
    except Exception as e:
        logger.error(f"Error placing LIMIT order: {str(e)}", exc_info=True)
        raise

def place_stop_market_order(symbol: str, side: str, quantity: float, stop_price: float) -> dict:
    """Places a STOP_MARKET order and returns the details."""
    logger.info(f"Placing STOP_MARKET {side} order | symbol={symbol} | qty={quantity} | stopPrice={stop_price}")
    try:
        response = client.place_order(
            symbol=symbol, side=side, type="STOP_MARKET", quantity=quantity, stopPrice=stop_price
        )
        result = {
            "orderId": response.get("orderId"),
            "status": response.get("status"),
            "executedQty": response.get("executedQty"),
            "raw": response
        }
        logger.info(f"Order success: {result}")
        return result
    except Exception as e:
        logger.error(f"Error placing STOP_MARKET order: {str(e)}", exc_info=True)
        raise
