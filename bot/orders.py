import logging


class OrderManager:

    def __init__(self, client):
        self.client = client

    def place_order(
        self,
        symbol,
        side,
        order_type,
        quantity,
        price=None,
        stop_price=None
    ):

        try:

            logging.info(f"Placing order: {symbol} {side} {order_type}")

            if order_type == "MARKET":

                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="MARKET",
                    quantity=quantity
                )

            elif order_type == "LIMIT":

                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="LIMIT",
                    timeInForce="GTC",
                    quantity=quantity,
                    price=price
                )

            elif order_type == "STOP_LIMIT":

                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="STOP",
                    timeInForce="GTC",
                    quantity=quantity,
                    price=price,
                    stopPrice=stop_price,
                    workingType="MARK_PRICE"
                )

            logging.info(f"Order Response: {order}")

            return order

        except Exception as e:

            logging.error(f"Order Error: {str(e)}")
            raise
