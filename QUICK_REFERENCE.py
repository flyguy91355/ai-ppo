#!/usr/bin/env python3
"""
🏆 AI PPO GOLDEN STATE - QUICK REFERENCE CARD 🏆

==================== EMERGENCY COMMANDS ====================

🚨 SOMETHING BROKEN? USE THESE COMMANDS:

1. QUICK RESET (RECOMMENDED):
   python emergency_reset.py --reset

2. FORCE RESET (NO QUESTIONS):  
   python emergency_reset.py --force

3. CHECK WHAT'S WRONG:
   python system_restore.py validate

4. LIST ALL BACKUPS:
   python system_restore.py list

==================== TEST COMMANDS ====================

✅ VERIFY EVERYTHING WORKS:
   python test_gui_data.py

✅ START THE GUI:
   cd gui && python run_gui.py
   Then visit: http://localhost:8504

✅ TEST ALPACA DIRECTLY:
   python test_alpaca_direct.py

==================== BACKUP COMMANDS ====================

📦 CREATE NEW BACKUP:
   python system_restore.py snapshot --name "my_backup"

📦 CREATE NEW GOLDEN STATE:
   python system_restore.py golden

📦 RESTORE FROM BACKUP:
   python system_restore.py restore --name "backup_name" --confirm

==================== GOLDEN STATE FEATURES ====================

✅ YFinance data provider working
✅ Alpaca data provider working  
✅ GUI auto-detects credentials from .env
✅ Real market data (no more sample data)
✅ WebSocket streaming functional
✅ Data analysis shows live prices
✅ Emergency restore system available

==================== WHAT TO DO AFTER RESET ====================

1. python system_restore.py validate  # Check health
2. python test_gui_data.py            # Test data
3. cd gui && python run_gui.py        # Start GUI
4. Visit http://localhost:8504        # Use interface

==================== FILES THAT WILL BE RESTORED ====================

• src/data/data_client.py       (Multi-provider data client)
• src/data/realtime_alpaca.py   (WebSocket streaming) 
• gui/app.py                    (Main GUI with real data)
• gui/run_gui.py               (GUI launcher)
• config/alpaca_config.yaml    (Configuration template)
• All test files that work
• Your .env credentials (PRESERVED!)

==================== TROUBLESHOOTING ====================

❌ "Golden state backup not found"
   → Run: python system_restore.py golden

❌ "Import errors after restore" 
   → Run: pip install -r requirements.txt

❌ "GUI won't start"
   → Run: python system_restore.py validate
   → Check: cd gui && python run_gui.py

❌ "No data loading"
   → Check: .env file has ALPACA_API_KEY and ALPACA_SECRET_KEY
   → Test: python test_gui_data.py

==================== REMEMBER ====================

📅 Golden State Date: September 18, 2025
🎯 Status: FULLY FUNCTIONAL - All features working
💾 Backup Location: system_backups/
🔑 Credentials: Always preserved in .env
🛡️ Safety: Multiple restore points available

🏆 THIS IS YOUR "GO TO" WORKING STATE! 🏆
"""

if __name__ == "__main__":
    print(__doc__)