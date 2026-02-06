import argparse
import logging

from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.validators import validate_inputs
from bot.logging_config import setup_logger


def main():

    setup_logger()

    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)
    parser.add_argument("--stop_price", type=float)

    args = parser.parse_args()

    try:

        side, order_type = validate_inputs(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price,
            args.stop_price
        )

        print("\nOrder Request:")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Qty: {args.quantity}")
        print(f"Price: {args.price}")
        print(f"Stop Price: {args.stop_price}\n")

        client = BinanceClient()
        manager = OrderManager(client.client)

        order = manager.place_order(
            args.symbol,
            side,
            order_type,
            args.quantity,
            args.price,
            args.stop_price
        )

        print("Order Success ✅")
        print(f"Order ID: {order.get('orderId', 'N/A')}")
        print(f"Status: {order.get('status', 'N/A')}")
        print(f"Executed Qty: {order.get('executedQty', '0')}")
        print(f"Avg Price: {order.get('avgPrice', 'N/A')}")


    except Exception as e:

        print("Order Failed ❌")
        print("Reason:", str(e))
        logging.error(str(e))


if __name__ == "__main__":
    main()
