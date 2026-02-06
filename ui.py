import streamlit as st
import logging

from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.validators import validate_inputs
from bot.logging_config import setup_logger


# Setup
setup_logger()
logging.basicConfig(level=logging.INFO)


st.set_page_config(
    page_title="Trading Bot",
    page_icon="📈",
    layout="centered"
)


st.title("📈 Binance Futures Trading Bot")
st.write("Place Market, Limit, and Stop-Limit orders on Binance Futures Testnet.")


# Input Fields
symbol = st.text_input("Symbol", value="BTCUSDT")

side = st.selectbox(
    "Side",
    ["BUY", "SELL"]
)

order_type = st.selectbox(
    "Order Type",
    ["MARKET", "LIMIT", "STOP_LIMIT"]
)

quantity = st.number_input(
    "Quantity",
    min_value=0.001,
    value=0.002,
    step=0.001
)

price = st.number_input(
    "Price (For LIMIT / STOP_LIMIT)",
    min_value=0.0,
    value=0.0,
    step=100.0
)

stop_price = st.number_input(
    "Stop Price (For STOP_LIMIT)",
    min_value=0.0,
    value=0.0,
    step=100.0
)


st.divider()


# Button
if st.button("🚀 Place Order"):

    try:

        side_val, order_type_val = validate_inputs(
            symbol,
            side,
            order_type,
            quantity,
            price if price > 0 else None,
            stop_price if stop_price > 0 else None
        )

        st.info("Placing order...")

        client = BinanceClient()
        manager = OrderManager(client.client)

        order = manager.place_order(
            symbol,
            side_val,
            order_type_val,
            quantity,
            price if price > 0 else None,
            stop_price if stop_price > 0 else None
        )

        st.success("✅ Order Placed Successfully")

        st.subheader("Order Details")

        st.write("Order ID:", order.get("orderId", "N/A"))
        st.write("Status:", order.get("status", "N/A"))
        st.write("Executed Qty:", order.get("executedQty", "0"))
        st.write("Avg Price:", order.get("avgPrice", "N/A"))


    except Exception as e:

        st.error("❌ Order Failed")
        st.write(str(e))
