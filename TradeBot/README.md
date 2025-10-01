# Binance Futures Trading Bot

A simple trading bot for Binance Futures that allows users to place market and limit orders through a command-line interface.

## Features

- Support for both market and limit orders
- Practice trading with Binance Futures testnet
- Comprehensive logging system
- User-friendly command-line interface
- Input validation and error handling

## Prerequisites

- Python 3.6 or higher
- Binance account
- Binance API key and secret (with Futures trading permissions)

## Installation

1. Clone or download this repository
2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Configuration

Before using the bot, you'll need:
1. A Binance account
2. API key and secret from Binance
   - Go to your Binance account
   - Navigate to API Management
   - Create a new API key
   - Enable Futures trading permissions
   - Save your API key and secret safely

## Usage

1. Run the bot:
   ```
   python bot.py
   ```

2. When prompted:
   - Enter your Binance API key and secret
   - Select the trading pair (e.g., BTCUSDT)
   - Choose order type (market/limit)
   - Enter the quantity to trade
   - For limit orders, specify the price

3. The bot will execute your order and show the results

## Trading Bot Features

- **Market Orders**: Execute trades immediately at the best available price
- **Limit Orders**: Place orders to be executed at a specific price
- **Testnet Support**: Practice trading without using real funds
- **Logging**: All actions are logged in `trading_bot.log`

## Safety Features

- Input validation for all user inputs
- Error handling for API calls
- Testnet mode by default for safe practice
- Comprehensive logging for tracking all actions

## Disclaimer

This is a basic trading bot for educational purposes. Use at your own risk. Always test with small amounts and preferably on testnet first.

## License

This project is open source and available under the MIT License.