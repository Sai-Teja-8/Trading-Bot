def validate_symbol(symbol: str) -> str:
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol must be a non-empty string (e.g. BTCUSDT)")
    symbol = symbol.upper().strip()
    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must end with USDT (e.g. BTCUSDT, ETHUSDT)")
    return symbol

def validate_side(side: str) -> str:
    side = side.upper().strip()
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")
    return side

def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper().strip()
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")
    return order_type

def validate_quantity(quantity: float) -> float:
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")
    return quantity

def validate_price(price: float | None, order_type: str) -> float | None:
    if order_type == "MARKET":
        if price is not None:
            raise ValueError("Price should not be provided for MARKET orders")
        return None
    if price is None or price <= 0:
        raise ValueError("Price must be > 0 for LIMIT orders")
    return price