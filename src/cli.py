import argparse
from src.bot import BasicBot

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading pair e.g., BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT", "STOP", "TWAP"])
    parser.add_argument("--slices", required=False, type=int, default=5)
    parser.add_argument("--interval", required=False, type=int, default=5)
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", required=False, type=float)
    parser.add_argument("--stop", required=False, type=float)

    args = parser.parse_args()

    bot = BasicBot()

    if args.type == "MARKET":
        result = bot.place_market_order(args.symbol, args.side, args.quantity)

    elif args.type == "LIMIT":
        if not args.price:
            print("Error: LIMIT order requires --price")
            return
        result = bot.place_limit_order(args.symbol, args.side, args.quantity, args.price)

    elif args.type == "STOP":
        if not args.stop or not args.price:
            print("Error: STOP order requires --stop and --price")
            return
        result = bot.place_stop_limit_order(args.symbol, args.side, args.quantity, args.stop, args.price)
    elif args.type == "TWAP":
        result = bot.place_twap_order(
            args.symbol,
            args.side,
            args.quantity,
            slices=args.slices,
            interval=args.interval
        )
   
    print("\n===== ORDER RESULT =====")
    print(result)
    print("=========================\n")

if __name__ == "__main__":
    main()
