import re

def validate_symbol(symbol: str) -> str:
    """Validates and formats the trading symbol."""
    symbol = symbol.strip().upper()
    if not symbol:
        raise ValueError("Symbol cannot be empty.")
    if not re.match(r"^[A-Z]{2,20}$", symbol):
        raise ValueError("Symbol must consist of 2 to 20 uppercase letters.")
    return symbol

def validate_side(side: str) -> str:
    """Validates the order side."""
    side = side.strip().upper()
    if side not in ("BUY", "SELL"):
        raise ValueError("Side must be exactly 'BUY' or 'SELL'.")
    return side

def validate_order_type(order_type: str) -> str:
    """Validates the order type."""
    order_type = order_type.strip().upper()
    if order_type not in ("MARKET", "LIMIT", "STOP_MARKET"):
        raise ValueError("Order type must be 'MARKET', 'LIMIT', or 'STOP_MARKET'.")
    return order_type

def validate_quantity(quantity: str) -> float:
    """Validates the order quantity."""
    try:
        qty = float(quantity)
    except ValueError:
        raise ValueError("Quantity must be a valid number.")
    if qty <= 0:
        raise ValueError("Quantity must be greater than 0.")
    return round(qty, 3)

def validate_price(price: str) -> float:
    """Validates the order price."""
    try:
        p = float(price)
    except ValueError:
        raise ValueError("Price must be a valid number.")
    if p <= 0:
        raise ValueError("Price must be greater than 0.")
    return round(p, 2)

def validate_stop_price(stop_price: str) -> float:
    """Validates the order stop price."""
    try:
        sp = float(stop_price)
    except ValueError:
        raise ValueError("Stop price must be a valid number.")
    if sp <= 0:
        raise ValueError("Stop price must be greater than 0.")
    return round(sp, 2)

def validate_all(symbol, side, order_type, quantity, price=None, stop_price=None) -> dict:
    """Runs all validators and ensures required fields are present for the given order type."""
    data = {
        "symbol": validate_symbol(symbol),
        "side": validate_side(side),
        "order_type": validate_order_type(order_type),
        "quantity": validate_quantity(quantity),
        "price": None,
        "stop_price": None
    }
    
    if data["order_type"] == "LIMIT":
        if price is None:
            raise ValueError("--price is required for LIMIT orders")
        data["price"] = validate_price(price)
        
    elif data["order_type"] == "STOP_MARKET":
        if stop_price is None:
            raise ValueError("--stop-price is required for STOP_MARKET orders")
        data["stop_price"] = validate_stop_price(stop_price)
        
    return data
