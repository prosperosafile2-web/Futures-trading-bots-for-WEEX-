import ccxt
import json

def load_credentials():
    # Load API credentials from the configuration file
    with open('configs/api_config.json', 'r') as file:
        return json.load(file)

def initialize_weex():
    # Load the API credentials
    credentials = load_credentials()
    
    # Initialize the WEEX exchange connection using ccxt
    exchange = ccxt.weex({
        'apiKey': credentials['apiKey'],
        'secret': credentials['secret'],
    })

    return exchange

def fetch_markets(exchange):
    # Fetch available markets/tickers
    try:
        markets = exchange.fetch_tickers()
        print("Market data fetched successfully.")
        return markets
    except Exception as e:
        print(f"Error fetching market data: {e}")
        return None

def place_order(exchange, symbol, order_type, side, amount, price=None):
    # Place an order (limit or market)
    try:
        if order_type == 'limit':
            order = exchange.create_limit_order(symbol, side, amount, price)
        elif order_type == 'market':
            order = exchange.create_market_order(symbol, side, amount)
        else:
            raise ValueError("Invalid order type. Use 'limit' or 'market'.")

        print("Order placed successfully:", order)
        return order
    except Exception as e:
        print(f"Error placing order: {e}")
        return None

def main():
    # Initialize the WEEX connection
    exchange = initialize_weex()

    if exchange:
        # Fetch market data
        markets = fetch_markets(exchange)
        
        if markets:
            # Print sample ticker data
            print("Sample ticker data:")
            for symbol, data in list(markets.items())[:5]:  # Display data for the first 5 symbols
                print(f"{symbol}: {data}")

        # Place a sample market order (replace with actual trading pair and values)
        # Example: place_order(exchange, 'BTC/USDT', 'market', 'buy', 0.01)

if __name__ == "__main__":
    main()