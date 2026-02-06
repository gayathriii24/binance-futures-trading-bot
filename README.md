📈 Binance Futures Testnet Trading Bot (Python)

## Overview
This project is a command-line based trading bot developed in Python for placing orders on the Binance Futures Testnet (USDT-M). The application allows users to place Market, Limit, and Stop-Limit orders using Binance’s API in a structured, reusable, and reliable way.

The main objective of this project is to demonstrate API integration, clean code organization, input validation, logging, and proper error handling in a real-world trading environment using test funds.

All trading operations are performed on the Binance Futures Testnet and do not involve real money.

## Features
Place Market orders (BUY / SELL)
Place Limit orders (BUY / SELL)
Place Stop-Limit orders (bonus feature)
Command-line interface (CLI) using argparse
Input validation for all parameters
Centralized Binance API client
Structured project layout
Logging of requests, responses, and errors
Exception handling for API and network issues
Secure API key management using environment variables

## Project Structure
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance API client wrapper
│   ├── orders.py          # Order placement logic
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Logging setup
│
├── logs/
│   └── sample_bot.log            # Application logs
│
├── cli.py                 # CLI entry point
├── requirements.txt       # Dependencies
├── README.md              # Documentation
├── .gitignore             # Ignored files
└── .env                   # API credentials (not uploaded)

## Prerequisites

Before running this project, make sure you have:
Python 3.8 or higher installed
A Binance Futures Testnet account
Binance Futures Testnet API Key and Secret
Basic knowledge of command-line usage

## Binance Testnet Setup
Open the Binance Futures Testnet website:
https://testnet.binancefuture.com
Log in using your Binance account.
Go to API Management.
Create a new API key using the “System Generated” option.
Enable reading permission.
Copy the API Key and Secret.
Go to Wallet → Get Test Funds and request USDT.
Make sure you have sufficient test balance before placing orders.

## Installation and Setup
### Step 1: Clone or Download the Project
If using GitHub:
git clone <repository-url>
cd trading_bot
If using ZIP, extract the folder and open it in VS Code.

### Step 2: Create Virtual Environment (Recommended)
python -m venv venv
Activate it:
Windows:
venv\Scripts\activate

macOS / Linux:

source venv/bin/activate

### Step 3: Install Dependencies
pip install -r requirements.txt

### Step 4: Configure API Keys
Create a file named .env in the project root.

## Add the following:

BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_secret_key_here
Do not share this file or upload it to GitHub.

## How to Run the Application

All commands are executed from the project root folder.

Make sure your virtual environment is activated before running.

1. Market Order Example
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002


This places a market buy order for BTCUSDT.

2. Limit Order Example
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 75000


This places a limit sell order at the specified price.

If the market price does not reach the limit, the order remains open.

3. Stop-Limit Order Example (Bonus Feature)
python cli.py --symbol BTCUSDT --side SELL --type STOP_LIMIT --quantity 0.002 --price 69500 --stop_price 70000


This creates a stop-loss style order.

When the price reaches 70000, a limit order is placed at 69500.

## Command Line Arguments
Argument	Description	Required
--symbol	Trading pair (e.g., BTCUSDT)	Yes
--side	BUY or SELL	Yes
--type	MARKET, LIMIT, STOP_LIMIT	Yes
--quantity	Order quantity	Yes
--price	Limit price	For LIMIT and STOP_LIMIT
--stop_price	Trigger price	For STOP_LIMIT

## Output Format
After submitting an order, the application prints:

Order request summary
Order ID (if available)
Order status
Executed quantity
Average price
Success or failure message

Example:

Order Success 
Order ID: 12345678
Status: NEW
Executed Qty: 0.002
Avg Price: 71250.5

## Logging
All API requests, responses, and errors are logged in:
logs/sample_bot.log

This includes:
Order requests
Binance API responses
Validation errors
Network and API exceptions
Logs can be used for debugging and auditing.

## Error Handling
The application handles common error scenarios such as:
Invalid input values
Missing parameters
Invalid API credentials
Insufficient balance
Network failures
Binance API errors
Errors are displayed to the user and also written to the log file.

## Security Practices
API credentials are stored in .env file
.env is excluded using .gitignore
No credentials are hard-coded
Withdrawals are disabled on API keys
Testnet is used instead of real funds

## Lightweight Web Interface
In addition to the command-line interface, this project also provides a simple web-based interface built using Streamlit. The UI allows users to place trades without using terminal commands and is useful for quick testing and demonstrations.

The interface supports Market, Limit, and Stop-Limit orders and uses the same backend logic as the CLI, ensuring consistent behavior.

### Running the Web Interface
Make sure all dependencies are installed before starting.
pip install streamlit

Start the application using:
streamlit run ui.py

After running the command, the application will automatically open in the browser. If it does not open, visit:

http://localhost:8501

### Using the Interface
The web interface provides the following inputs:
Symbol input field (for example: BTCUSDT)
Dropdown for selecting Buy or Sell
Dropdown for selecting order type
Quantity input field
Price field (for Limit and Stop-Limit orders)
Stop price field (for Stop-Limit orders)

After filling in the required fields, click the “Place Order” button to submit the order. The application will display the order status and relevant details once the request is processed.

### Notes
The UI is intended for local testing and demonstration purposes.
All trades are executed on the Binance Futures Testnet using test funds.
API credentials are loaded from the .env file and are never exposed through the interface.
Errors and failed requests are displayed on the screen and recorded in the log file.

## Assumptions
User has activated Binance Futures Testnet account
User has requested test funds
Internet connection is available
Trading pairs used are supported on testnet

## Possible Improvements
This project can be extended further with:
Trailing stop orders
Grid trading strategy
Portfolio management
Web-based dashboard
Risk management rules
Position sizing logic
Database integration

## Conclusion
This project demonstrates the implementation of a functional trading bot using Binance Futures Testnet. It focuses on clean architecture, modular design, secure credential handling, and practical error management. The application can be easily extended to support additional trading strategies and automation features.

Author
Gayathri Poojary