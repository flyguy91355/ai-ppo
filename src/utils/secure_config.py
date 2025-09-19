"""
Secure configuration handler for API keys and sensitive data.
"""

import os
import json
from pathlib import Path
from typing import Dict, Optional
import logging
from dotenv import load_dotenv
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

logger = logging.getLogger(__name__)

class SecureConfig:
    """Secure configuration manager for API keys and sensitive data."""
    
    def __init__(self, config_dir: str = None):
        """Initialize secure configuration manager."""
        self.config_dir = config_dir or os.path.dirname(os.path.dirname(__file__))
        self.env_file = os.path.join(self.config_dir, '.env')
        self.secure_file = os.path.join(self.config_dir, '.secure_config')
        self._load_environment()
    
    def _load_environment(self):
        """Load environment variables from .env file."""
        if os.path.exists(self.env_file):
            load_dotenv(self.env_file)
            logger.info("Loaded environment variables from .env")
        else:
            logger.warning("No .env file found. Please create one from .env.example")
    
    def get_api_keys(self) -> Dict[str, str]:
        """Get API keys from environment variables."""
        keys = {
            'finnhub': os.getenv('FINNHUB_API_KEY', ''),
            'binance_key': os.getenv('BINANCE_API_KEY', ''),
            'binance_secret': os.getenv('BINANCE_SECRET_KEY', '')
        }
        
        # Validate keys
        missing = [k for k, v in keys.items() if not v]
        if missing:
            logger.warning(f"Missing API keys: {', '.join(missing)}")
            
        return keys
    
    def validate_api_keys(self) -> bool:
        """Validate that all required API keys are present."""
        keys = self.get_api_keys()
        return all(keys.values())
    
    def setup_from_input(self):
        """Interactive setup for API keys."""
        print("\nAPI Key Setup")
        print("-" * 50)
        
        # Finnhub setup
        print("\n1. Finnhub API Setup:")
        print("   Go to https://finnhub.io/register")
        print("   - Create a free account")
        print("   - Get your API key from the dashboard")
        finnhub_key = input("Enter your Finnhub API key: ").strip()
        
        # Binance setup
        print("\n2. Binance API Setup:")
        print("   Go to https://www.binance.com/en/register")
        print("   - Create a free account")
        print("   - Go to API Management")
        print("   - Create a new API key")
        binance_key = input("Enter your Binance API key: ").strip()
        binance_secret = input("Enter your Binance secret key: ").strip()
        
        # Create .env file
        env_content = f"""# API Keys for real-time data feeds
FINNHUB_API_KEY={finnhub_key}
BINANCE_API_KEY={binance_key}
BINANCE_SECRET_KEY={binance_secret}
"""
        
        with open(self.env_file, 'w') as f:
            f.write(env_content)
        
        print("\nConfiguration saved to .env file")
        print("API keys are ready to use!")
        
        # Reload environment
        self._load_environment()
        
    def test_connections(self) -> Dict[str, bool]:
        """Test API connections to verify keys are working."""
        import finnhub
        from binance.client import Client as BinanceClient
        
        results = {}
        
        # Test Finnhub
        try:
            client = finnhub.Client(api_key=os.getenv('FINNHUB_API_KEY'))
            _ = client.symbol_lookup('AAPL')
            results['finnhub'] = True
        except Exception as e:
            logger.error(f"Finnhub connection failed: {e}")
            results['finnhub'] = False
        
        # Test Binance
        try:
            client = BinanceClient(
                os.getenv('BINANCE_API_KEY'),
                os.getenv('BINANCE_SECRET_KEY')
            )
            _ = client.get_system_status()
            results['binance'] = True
        except Exception as e:
            logger.error(f"Binance connection failed: {e}")
            results['binance'] = False
            
        return results