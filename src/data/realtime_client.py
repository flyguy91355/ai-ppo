"""
Real-time data client implementation using Alpaca for stocks and Binance for crypto.
"""

import websocket
import json
import threading
import queue
import logging
from typing import Dict, List, Optional, Callable
from datetime import datetime
import hmac
import hashlib
import time
import os
from dotenv import load_dotenv

# Load environment variables for API keys
load_dotenv()

logger = logging.getLogger(__name__)

class RealtimeDataClient:
    """Real-time market data client with WebSocket connections."""
    
    def __init__(self):
        self.alpaca_key = os.getenv('ALPACA_API_KEY')
        self.alpaca_secret = os.getenv('ALPACA_API_SECRET')
        self.binance_key = os.getenv('BINANCE_API_KEY')
        self.binance_secret = os.getenv('BINANCE_API_SECRET')
        
        self.stock_ws = None
        self.crypto_ws = None
        self.data_queue = queue.Queue()
        self.callbacks = []
        
    def connect_stock_stream(self):
        """Connect to Alpaca's real-time stock data stream."""
        ws_url = "wss://stream.data.alpaca.markets/v2/iex"
        
        def on_message(ws, message):
            data = json.loads(message)
            self.data_queue.put(('stock', data))
            for callback in self.callbacks:
                callback('stock', data)
        
        def on_error(ws, error):
            logger.error(f"Stock WebSocket error: {error}")
            
        def on_close(ws, close_status_code, close_msg):
            logger.info("Stock WebSocket connection closed")
            
        def on_open(ws):
            auth_data = {
                "action": "auth",
                "key": self.alpaca_key,
                "secret": self.alpaca_secret
            }
            ws.send(json.dumps(auth_data))
            logger.info("Stock WebSocket connected")
            
        self.stock_ws = websocket.WebSocketApp(
            ws_url,
            on_message=on_message,
            on_error=on_error,
            on_close=on_close,
            on_open=on_open
        )
        
        wst = threading.Thread(target=self.stock_ws.run_forever)
        wst.daemon = True
        wst.start()
        
    def connect_crypto_stream(self):
        """Connect to Binance's real-time crypto data stream."""
        ws_url = "wss://stream.binance.com:9443/ws"
        
        def on_message(ws, message):
            data = json.loads(message)
            self.data_queue.put(('crypto', data))
            for callback in self.callbacks:
                callback('crypto', data)
        
        def on_error(ws, error):
            logger.error(f"Crypto WebSocket error: {error}")
            
        def on_close(ws, close_status_code, close_msg):
            logger.info("Crypto WebSocket connection closed")
            
        def on_open(ws):
            # Subscribe to trade streams for specific pairs
            subscribe_message = {
                "method": "SUBSCRIBE",
                "params": [
                    "btcusdt@trade",
                    "ethusdt@trade"
                ],
                "id": 1
            }
            ws.send(json.dumps(subscribe_message))
            logger.info("Crypto WebSocket connected")
            
        self.crypto_ws = websocket.WebSocketApp(
            ws_url,
            on_message=on_message,
            on_error=on_error,
            on_close=on_close,
            on_open=on_open
        )
        
        wst = threading.Thread(target=self.crypto_ws.run_forever)
        wst.daemon = True
        wst.start()
    
    def add_callback(self, callback: Callable):
        """Add a callback function to handle incoming data."""
        self.callbacks.append(callback)
        
    def remove_callback(self, callback: Callable):
        """Remove a callback function."""
        if callback in self.callbacks:
            self.callbacks.remove(callback)
            
    def start(self):
        """Start all data streams."""
        self.connect_stock_stream()
        self.connect_crypto_stream()
        
    def stop(self):
        """Stop all data streams."""
        if self.stock_ws:
            self.stock_ws.close()
        if self.crypto_ws:
            self.crypto_ws.close()
            
    def get_last_price(self, symbol: str) -> Optional[float]:
        """Get the most recent price for a symbol."""
        # Implementation depends on stored data strategy
        pass