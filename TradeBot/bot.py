import logging
from binance.client import Client
from binance.enums import *
import sys

logging.basicConfig(
    filename="trading_bot.log", 
    level=logging.INFO,         
    format="%(asctime)s - %(levelname)s - %(message)s" )

class BasicBot:
    """
    A simple trading bot for Binance Futures trading.
    This bot can place market and limit orders on the Binance Futures platform.
    """
    
    def __init__(self, api_key, api_secret, testnet=True):
        """
        Initialize the trading bot with Binance API credentials.
        
        Args:
            api_key (str): Your Binance API key
            api_secret (str): Your Binance API secret
            testnet (bool): If True, use testnet for practice trading without real money
        """
        # Create a Binance client with the provided credentials
        self.client = Client(api_key, api_secret)
        
        # If using testnet (practice mode), set the appropriate URL
        if testnet:
            self.client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'
        logging.info("Successfully initialized Binance Client")

    def place_order(self, symbol, side, order_type, quantity, price=None):
        """
        Place a trading order on Binance Futures.
        
        Args:
            symbol (str): Trading pair (e.g., 'BTCUSDT')
            side (str): 'BUY' or 'SELL'
            order_type (str): 'market' or 'limit'
            quantity (float): Amount to buy/sell
            price (float, optional): Required for limit orders, ignored for market orders
            
        Returns:
            dict: Order details if successful, None if failed
        """
        try:
            # Log the order details before placing it
            logging.info(f"Attempting to place {order_type} {side} order: {quantity} {symbol} at price {price}")
            
            # Handle market orders (immediate execution at best available price)
            if order_type.lower() == "market":
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type=ORDER_TYPE_MARKET,
                    quantity=quantity
                )
            
            # Handle limit orders (execution only at specified price or better)
            elif order_type.lower() == "limit":
                if price is None:
                    raise ValueError("Price must be provided for limit orders")
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type=ORDER_TYPE_LIMIT,
                    timeInForce=TIME_IN_FORCE_GTC,  # Good Till Cancelled
                    quantity=quantity,
                    price=str(price)
                )
            else:
                raise ValueError("Unsupported order type. Use 'market' or 'limit'")
            
            # Log and return the successful order
            logging.info(f"Order successfully placed. Response: {order}")
            print("Order placed successfully:", order)
            return order

        except Exception as e:
            # Log and display any errors that occur
            logging.error(f"Failed to place order: {e}")
            print(f"Error placing order: {e}")
            return None

def main():
    """
    Main function to run the trading bot interactively.
    Allows users to input trading parameters and place orders through command line.
    """
    # Get API credentials from user
    print("\n=== Binance Futures Trading Bot ===")
    print("Note: This bot will run in testnet mode (practice trading)")
    api_key = input("Enter your Binance API Key: ").strip()
    api_secret = input("Enter your Binance API Secret: ").strip()
    
    # Initialize the trading bot
    bot = BasicBot(api_key, api_secret, testnet=True)
    
    # Main trading loop
    while True:
        try:
            print("\n=== Place New Order ===")
            
            # Get trading pair (e.g., BTCUSDT)
            symbol = input("Enter trading pair (e.g., BTCUSDT): ").upper().strip()
            
            # Get trade direction (BUY/SELL)
            while True:
                side = input("Enter trade direction (BUY/SELL): ").upper().strip()
                if side in ['BUY', 'SELL']:
                    break
                print("Invalid input! Please enter either 'BUY' or 'SELL'")
            
            # Get order type (market/limit)
            while True:
                order_type = input("Enter order type (market/limit): ").lower().strip()
                if order_type in ['market', 'limit']:
                    break
                print("Invalid input! Please enter either 'market' or 'limit'")
            
            # Get trade quantity
            quantity = float(input("Enter quantity to trade: ").strip())
            
            # Get price for limit orders
            price = None
            if order_type == "limit":
                price = float(input("Enter limit price: ").strip())
            
            # Place the order
            bot.place_order(symbol, side, order_type, quantity, price)
            
            # Ask if user wants to place another order
            while True:
                cont = input("\nWould you like to place another order? (y/n): ").lower().strip()
                if cont in ['y', 'n']:
                    break
                print("Invalid input! Please enter 'y' for yes or 'n' for no")
            
            if cont == 'n':
                print("\nThank you for using the trading bot!")
                break
                
        except ValueError as e:
            print(f"\nError: Invalid input - {e}")
            print("Please try again with valid input values")
            
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}")
            print("Please try again")

if __name__ == "__main__":
    main()
