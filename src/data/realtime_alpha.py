"""
Enhanced real-time data client using Alpha Vantage API.
Provides more frequent updates than yfinance with better reliability.
"""

import requests
import pandas as pd
import time
import logging
from datetime import datetime
import threading
from typing import Dict, Optional, List, Callable
import queue

logger = logging.getLogger(__name__)

class AlphaVantageClient:
    """Real-time market data client using Alpha Vantage."""
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize the client with API key."""
        self.api_key = api_key or "demo"  # Use demo key if none provided
        self.base_url = "https://www.alphavantage.co/query"
        self.data_queue = queue.Queue()
        self.update_thread = None
        self.running = False
        self.last_prices = {}
        self.callbacks = []
        
    def get_intraday_data(self, symbol: str, interval: str = "1min") -> pd.DataFrame:
        """
        Get real-time intraday data for a symbol.
        
        Args:
            symbol: Stock symbol (e.g., 'AAPL')
            interval: Time interval between data points (1min, 5min, 15min, 30min, 60min)
        """
        params = {
            "function": "TIME_SERIES_INTRADAY",
            "symbol": symbol,
            "interval": interval,
            "apikey": self.api_key,
            "outputsize": "compact"
        }
        
        try:
            response = requests.get(self.base_url, params=params)
            data = response.json()
            
            if "Time Series" in data:
                time_series = data[f"Time Series ({interval})"]
                df = pd.DataFrame.from_dict(time_series, orient="index")
                df.index = pd.to_datetime(df.index)
                df.columns = ["Open", "High", "Low", "Close", "Volume"]
                return df
            else:
                logger.warning(f"No data returned for {symbol}")
                return pd.DataFrame()
                
        except Exception as e:
            logger.error(f"Error fetching data for {symbol}: {str(e)}")
            return pd.DataFrame()
    
    def get_crypto_data(self, symbol: str, market: str = "USD") -> pd.DataFrame:
        """
        Get real-time crypto data.
        
        Args:
            symbol: Crypto symbol (e.g., 'BTC')
            market: Market currency (e.g., 'USD')
        """
        params = {
            "function": "CRYPTO_INTRADAY",
            "symbol": symbol,
            "market": market,
            "interval": "1min",
            "apikey": self.api_key
        }
        
        try:
            response = requests.get(self.base_url, params=params)
            data = response.json()
            
            if "Time Series Crypto (1min)" in data:
                time_series = data["Time Series Crypto (1min)"]
                df = pd.DataFrame.from_dict(time_series, orient="index")
                df.index = pd.to_datetime(df.index)
                df.columns = ["Open", "High", "Low", "Close", "Volume"]
                return df
            else:
                logger.warning(f"No data returned for {symbol}/{market}")
                return pd.DataFrame()
                
        except Exception as e:
            logger.error(f"Error fetching crypto data for {symbol}: {str(e)}")
            return pd.DataFrame()
    
    def start_streaming(self, symbols: List[str], update_interval: int = 60):
        """
        Start streaming data for given symbols.
        
        Args:
            symbols: List of symbols to stream
            update_interval: Update interval in seconds (min 60 for free API)
        """
        self.running = True
        
        def update_loop():
            while self.running:
                for symbol in symbols:
                    if symbol.endswith("/USD") or symbol.endswith("USDT"):
                        # Handle crypto pairs
                        base = symbol.split("/")[0] if "/" in symbol else symbol.replace("USDT", "")
                        df = self.get_crypto_data(base)
                    else:
                        # Handle stocks
                        df = self.get_intraday_data(symbol)
                    
                    if not df.empty:
                        latest = df.iloc[0]
                        self.last_prices[symbol] = float(latest["Close"])
                        
                        # Notify callbacks
                        data = {
                            "symbol": symbol,
                            "price": float(latest["Close"]),
                            "volume": float(latest["Volume"]),
                            "timestamp": datetime.now().isoformat()
                        }
                        
                        self.data_queue.put(data)
                        for callback in self.callbacks:
                            callback(data)
                
                time.sleep(update_interval)
        
        self.update_thread = threading.Thread(target=update_loop)
        self.update_thread.daemon = True
        self.update_thread.start()
    
    def stop_streaming(self):
        """Stop streaming data."""
        self.running = False
        if self.update_thread:
            self.update_thread.join()
    
    def add_callback(self, callback: Callable):
        """Add a callback for real-time data updates."""
        self.callbacks.append(callback)
    
    def remove_callback(self, callback: Callable):
        """Remove a callback."""
        if callback in self.callbacks:
            self.callbacks.remove(callback)
    
    def get_last_price(self, symbol: str) -> Optional[float]:
        """Get the most recent price for a symbol."""
        return self.last_prices.get(symbol)