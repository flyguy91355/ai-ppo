"""
Hybrid real-time data client using Binance WebSocket for crypto and Finnhub WebSocket for stocks.
Provides true real-time market data with minimal latency.
"""

import websocket
import json
import threading
import queue
import logging
from typing import Dict, List, Optional, Callable
from datetime import datetime
import finnhub
from binance import ThreadedWebsocketManager
from dotenv import load_dotenv
import os
import time

# Load environment variables
load_dotenv()

# Configure logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

class HybridDataClient:
    """Real-time market data client combining Binance and Finnhub data streams."""
    
    def __init__(self):
        """Initialize the hybrid client with both Binance and Finnhub connections."""
        # API Keys
        self.finnhub_key = os.getenv('FINNHUB_API_KEY', '')
        self.binance_key = os.getenv('BINANCE_API_KEY', '')
        self.binance_secret = os.getenv('BINANCE_SECRET_KEY', '')
        
        # Initialize clients
        self.finnhub_client = finnhub.Client(api_key=self.finnhub_key)
        self.binance_twm = ThreadedWebsocketManager(
            api_key=self.binance_key,
            api_secret=self.binance_secret
        )
        
        # Data management
        self.data_queue = queue.Queue()
        self.last_prices = {}
        self.callbacks = []
        self.running = False
        
        # WebSocket connections
        self.stock_ws = None
        self.symbols = set()
        
    def start(self, symbols: List[str]):
        """
        Start streaming data for the given symbols.
        
        Args:
            symbols: List of symbols (e.g., ['AAPL', 'MSFT', 'BTC/USDT'])
        """
        self.symbols = set(symbols)
        self.running = True
        
        # Separate crypto and stock symbols
        crypto_symbols = {s for s in symbols if '/' in s or s.endswith('USDT')}
        stock_symbols = self.symbols - crypto_symbols
        
        # Start Binance WebSocket for crypto
        if crypto_symbols:
            self.binance_twm.start()
            for symbol in crypto_symbols:
                # Convert symbol format (e.g., 'BTC/USDT' to 'btcusdt')
                formatted_symbol = symbol.replace('/', '').lower()
                self.binance_twm.start_symbol_ticker_socket(
                    callback=self._handle_binance_message,
                    symbol=formatted_symbol
                )
        
        # Start Finnhub WebSocket for stocks
        if stock_symbols:
            self._start_finnhub_stream(stock_symbols)
            
        logger.info(f"Started streaming for symbols: {symbols}")
    
    def _start_finnhub_stream(self, symbols: set):
        """Start Finnhub WebSocket connection for stock data."""
        def on_message(ws, message):
            data = json.loads(message)
            if data['type'] == 'trade':
                symbol = data['data'][0]['s']
                price = data['data'][0]['p']
                self.last_prices[symbol] = price
                
                update = {
                    'symbol': symbol,
                    'price': price,
                    'timestamp': datetime.now().isoformat(),
                    'source': 'finnhub'
                }
                
                self.data_queue.put(update)
                for callback in self.callbacks:
                    callback(update)
        
        def on_error(ws, error):
            logger.error(f"Finnhub WebSocket error: {error}")
            if self.running:
                logger.info("Attempting to reconnect...")
                time.sleep(5)
                self._start_finnhub_stream(symbols)
        
        def on_close(ws, close_status_code, close_msg):
            logger.info("Finnhub WebSocket connection closed")
            if self.running:
                logger.info("Attempting to reconnect...")
                time.sleep(5)
                self._start_finnhub_stream(symbols)
        
        def on_open(ws):
            logger.info("Finnhub WebSocket connected")
            # Subscribe to trades
            for symbol in symbols:
                ws.send(json.dumps({'type': 'subscribe', 'symbol': symbol}))
        
        # Create WebSocket connection
        websocket.enableTrace(True)
        self.stock_ws = websocket.WebSocketApp(
            f"wss://ws.finnhub.io?token={self.finnhub_key}",
            on_message=on_message,
            on_error=on_error,
            on_close=on_close,
            on_open=on_open
        )
        
        # Start WebSocket thread
        ws_thread = threading.Thread(target=self.stock_ws.run_forever)
        ws_thread.daemon = True
        ws_thread.start()
    
    def _handle_binance_message(self, msg):
        """Handle incoming Binance WebSocket messages."""
        try:
            if msg['e'] == 'error':
                logger.error(f"Binance WebSocket error: {msg['m']}")
                return
                
            symbol = msg['s']
            price = float(msg['c'])  # Current price
            
            # Add '/' to symbol if needed (e.g., 'BTCUSDT' -> 'BTC/USDT')
            formatted_symbol = f"{symbol[:-4]}/{symbol[-4:]}" if symbol.endswith('USDT') else symbol
            
            self.last_prices[formatted_symbol] = price
            
            update = {
                'symbol': formatted_symbol,
                'price': price,
                'timestamp': datetime.now().isoformat(),
                'source': 'binance'
            }
            
            self.data_queue.put(update)
            for callback in self.callbacks:
                callback(update)
                
        except Exception as e:
            logger.error(f"Error processing Binance message: {e}")
    
    def stop(self):
        """Stop all data streams."""
        self.running = False
        
        if self.stock_ws:
            self.stock_ws.close()
            
        if hasattr(self, 'binance_twm'):
            self.binance_twm.stop()
    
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