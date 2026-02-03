import argparse
from bot.client import BinanceClient
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price
from bot.logging_config import setup_logging

def main():
    setup_logging()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", type=str, required=True, help="e.g. BTCUSDT")
    parser.add_argument("--side", type=str, required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", type=str, required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float, required=False, help="Required only for LIMIT")

    args = parser.parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)

        print("\n" + "="*60)
        print("ORDER REQUEST SUMMARY")
        print("="*60)
        print(f"Symbol     : {symbol}")
        print(f"Side       : {side}")
        print(f"Type       : {order_type}")
        print(f"Quantity   : {quantity}")
        if price:
            print(f"Price      : {price}")
        print("="*60 + "\n")

        client = BinanceClient()
        order = client.place_order(symbol, side, order_type, quantity, price)

        print("\n" + "="*60)
        print("ORDER RESPONSE")
        print("="*60)
        print(f"Order ID       : {order.get('orderId')}")
        print(f"Status         : {order.get('status')}")
        print(f"Executed Qty   : {order.get('executedQty')}")
        print(f"Avg Price      : {order.get('avgPrice') or 'N/A'}")
        print("="*60)
        print("✅ SUCCESS: Order placed on Binance Futures Testnet!\n")

    except Exception as e:
        print(f"\n❌ ERROR: {e}")

if __name__ == "__main__":
    main()