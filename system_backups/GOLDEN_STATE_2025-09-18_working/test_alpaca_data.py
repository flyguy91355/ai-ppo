"""
Test the integrated Alpaca data provider.
"""
import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.data.data_client import DataClient
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_alpaca_data():
    """Test Alpaca data provider integration."""
    
    # Test configuration
    config = {
        'data_source': {
            'provider': 'alpaca'
        },
        'data_providers': {
            'alpaca': {
                'api_key': os.getenv('ALPACA_API_KEY'),
                'secret_key': os.getenv('ALPACA_SECRET_KEY'),
                'paper': True
            }
        }
    }
    
    try:
        # Initialize data client
        logger.info("🚀 Testing Alpaca data provider integration...")
        client = DataClient(config)
        
        # Test historical data
        logger.info("📊 Testing historical data...")
        symbol = "AAPL"
        historical_data = client.get_historical_data(symbol, period="5d", interval="1h")
        
        if not historical_data.empty:
            logger.info(f"✅ Historical data retrieved: {len(historical_data)} rows")
            logger.info(f"📈 Latest AAPL price: ${historical_data['Close'].iloc[-1]:.2f}")
        else:
            logger.error("❌ No historical data retrieved")
            return False
        
        # Test real-time data
        logger.info("📡 Testing real-time data...")
        realtime_data = client.get_realtime_data(symbol)
        
        if realtime_data:
            logger.info(f"✅ Real-time data retrieved")
            logger.info(f"💰 Current bid/ask: ${realtime_data.get('bid_price', 0):.2f} / ${realtime_data.get('ask_price', 0):.2f}")
        else:
            logger.error("❌ No real-time data retrieved")
            return False
        
        logger.info("🎉 Alpaca data provider integration successful!")
        return True
        
    except Exception as e:
        logger.error(f"❌ Error testing Alpaca integration: {e}")
        return False

if __name__ == "__main__":
    if test_alpaca_data():
        print("\n✅ Alpaca data integration is working!")
        print("🌐 You can now select 'alpaca' as your data source in the GUI")
    else:
        print("\n❌ Alpaca data integration failed")
        print("🔧 Check your API credentials in the .env file")