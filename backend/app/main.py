from prometheus_client import Gauge, start_http_server
import yfinance as yf
import time


ticker_gauges = {}
def register_tickers(ticker_list):
    """Create a gauge for each ticker dynamically."""
    for ticker in ticker_list:
        gauge = Gauge(
            f"{ticker.lower()}_price_usd",
            f"Current stock price for {ticker} (USD)"
        )
        ticker_gauges[ticker] = gauge

def fetch_price(ticker_symbols=[]):
    """Fetch and update the AAPL price once per minute."""
    while True:
        for ticker in ticker_symbols:
            try:
                tkr = yf.Ticker(ticker)
                price = tkr.info.get("regularMarketPrice")
                if price:
                    print(f"Updated {ticker} price: ${price}")
                else:
                    print(f"Could not fetch price for {ticker} from info either.")
            except Exception as e:
                print(f"Error fetching {ticker} price: {e}")

        time.sleep(10) 
        

if __name__ == "__main__":
    start_http_server(9000)
    print("Exporter running on http://0.0.0.0:9000/metrics")
    
    tickers = ['SAP', 'VIS']
    register_tickers(tickers)
    fetch_price(tickers)
