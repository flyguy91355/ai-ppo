#!/usr/bin/env python3
"""
Quick test to verify real data integration in the GUI
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.data.data_client import DataClient
from src.utils.config import create_default_config
from datetime import datetime, timedelta

def test_real_data_integration():
    """Test that we can fetch real data like the GUI does"""
    print("🧪 Testing real data integration...")
    
    # Create config like the GUI does
    config = create_default_config()
    
    # Test with different providers
    providers = ['yfinance', 'alpaca']
    
    for provider in providers:
        print(f"\n📊 Testing {provider.upper()} provider...")
        
        # Update config for this provider
        config['data_source'] = {'provider': provider}
        
        try:
            # Initialize DataClient like GUI does
            data_client = DataClient(config)
            
            # Test data fetching like GUI does
            end_date = datetime.now()
            start_date = end_date - timedelta(days=30)  # Last 30 days
            
            data = data_client.get_historical_data(
                symbol='AAPL',
                period='1mo',  # Last month
                interval='1d'
            )
            
            if data is not None and not data.empty:
                print(f"✅ {provider.upper()}: Successfully loaded {len(data)} data points")
                print(f"   📈 Latest price: ${data['Close'].iloc[-1]:.2f}")
                print(f"   📅 Date range: {data.index[0].strftime('%Y-%m-%d')} to {data.index[-1].strftime('%Y-%m-%d')}")
            else:
                print(f"⚠️ {provider.upper()}: No data returned")
                
        except Exception as e:
            print(f"❌ {provider.upper()}: Error - {str(e)}")
    
    print("\n🎯 GUI data integration test complete!")

if __name__ == "__main__":
    test_real_data_integration()