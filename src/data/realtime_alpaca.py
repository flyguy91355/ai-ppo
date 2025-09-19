"""
Real-time data streaming client using Alpaca API.
Based on the working realtime_client.py pattern.
"""
import websocket
import json
import threading
import queue
import logging
from typing import Dict, List, Optional, Callable
from datetime import datetime
import os
from dotenv import load_dotenv
from alpaca.trading.client import TradingClient

# Load environment variables for API keys
load_dotenv()

logger = logging.getLogger(__name__)

class AlpacaStreamClient:
    """
    Real-time market data client using Alpaca WebSocket API.
    """
    
    def __init__(self):
        """Initialize the Alpaca streaming client."""
        # Load API credentials
        self.api_key = os.getenv('ALPACA_API_KEY')
        self.secret_key = os.getenv('ALPACA_SECRET_KEY')
        
        if not self.api_key or not self.secret_key:
            raise ValueError("Alpaca API credentials not found in environment variables")
        
        # Initialize the trading client for account verification
        self.trading_client = TradingClient(
            api_key=self.api_key,
            secret_key=self.secret_key,
            paper=True
        )
        
        # WebSocket connection
        self.ws = None
        self.data_queue = queue.Queue()
        self.callbacks = []
        self.is_connected = False
        
    def verify_connection(self):
        """Verify API connection works."""
        try:
            account = self.trading_client.get_account()
            logger.info(f"Connected to Alpaca account: {account.id} (Status: {account.status})")
            return True
        except Exception as e:
            logger.error(f"Failed to verify Alpaca connection: {e}")
            return False
    
    def connect(self):
        """Connect to Alpaca's real-time data stream."""
        if not self.verify_connection():
            raise Exception("Failed to verify API connection")
            
        # Alpaca's WebSocket URL for real-time data
        ws_url = "wss://stream.data.alpaca.markets/v2/iex"
        
        def on_message(ws, message):
            try:
                data = json.loads(message)
                self.data_queue.put(data)
                for callback in self.callbacks:
                    callback(data)
            except json.JSONDecodeError as e:
                logger.error(f"Failed to parse WebSocket message: {e}")
        
        def on_error(ws, error):
            logger.error(f"WebSocket error: {error}")
            self.is_connected = False
            
        def on_close(ws, close_status_code, close_msg):
            logger.info("WebSocket connection closed")
            self.is_connected = False
            
        def on_open(ws):
            # Authenticate with Alpaca
            auth_data = {
                "action": "auth",
                "key": self.api_key,
                "secret": self.secret_key
            }
            ws.send(json.dumps(auth_data))
            logger.info("WebSocket connected and authenticated")
            self.is_connected = True
            
        self.ws = websocket.WebSocketApp(
            ws_url,
            on_message=on_message,
            on_error=on_error,
            on_close=on_close,
            on_open=on_open
        )
        
        # Start WebSocket in a separate thread
        wst = threading.Thread(target=self.ws.run_forever)
        wst.daemon = True
        wst.start()
        
        # Wait a moment for connection
        import time
        time.sleep(2)
        
        return self.is_connected
    
    def subscribe_trades(self, symbols: List[str]):
        """Subscribe to trade updates for given symbols."""
        if not self.is_connected:
            logger.error("Not connected to WebSocket")
            return False
            
        subscribe_data = {
            "action": "subscribe",
            "trades": symbols
        }
        self.ws.send(json.dumps(subscribe_data))
        logger.info(f"Subscribed to trades for: {', '.join(symbols)}")
        return True
    
    def subscribe_quotes(self, symbols: List[str]):
        """Subscribe to quote updates for given symbols."""
        if not self.is_connected:
            logger.error("Not connected to WebSocket")
            return False
            
        subscribe_data = {
            "action": "subscribe",
            "quotes": symbols
        }
        self.ws.send(json.dumps(subscribe_data))
        logger.info(f"Subscribed to quotes for: {', '.join(symbols)}")
        return True
    
    def subscribe_bars(self, symbols: List[str]):
        """Subscribe to bar updates for given symbols."""
        if not self.is_connected:
            logger.error("Not connected to WebSocket")
            return False
            
        subscribe_data = {
            "action": "subscribe",
            "bars": symbols
        }
        self.ws.send(json.dumps(subscribe_data))
        logger.info(f"Subscribed to bars for: {', '.join(symbols)}")
        return True
    
    def add_callback(self, callback: Callable):
        """Add a callback function to handle incoming data."""
        self.callbacks.append(callback)
        
    def remove_callback(self, callback: Callable):
        """Remove a callback function."""
        if callback in self.callbacks:
            self.callbacks.remove(callback)
    
    def close(self):
        """Close the WebSocket connection."""
        if self.ws:
            self.ws.close()
        self.is_connected = False
        logger.info("Closed WebSocket connection")