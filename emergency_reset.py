#!/usr/bin/env python3
"""
🚨 EMERGENCY RESET SCRIPT 🚨

Quick and simple system reset to restore the AI PPO Trading System
to its last known working state (Golden State from 2025-09-18).

Usage:
    python emergency_reset.py              # Show status and instructions
    python emergency_reset.py --reset      # Perform the reset (requires confirmation)
    python emergency_reset.py --force      # Force reset without confirmation

This script will:
1. Restore all critical files from the golden state backup
2. Reset configurations to working state
3. Validate the restoration was successful
"""

import os
import sys
import json
from pathlib import Path

def print_banner():
    """Print emergency reset banner."""
    print("🚨" * 50)
    print("🚨  AI PPO TRADING SYSTEM - EMERGENCY RESET  🚨")
    print("🚨" * 50)
    print()

def check_golden_state_exists():
    """Check if golden state backup exists."""
    backup_dir = Path(__file__).parent / "system_backups"
    golden_file = backup_dir / "GOLDEN_STATE_2025-09-18_working.zip"
    golden_dir = backup_dir / "GOLDEN_STATE_2025-09-18_working"
    
    return golden_file.exists() or golden_dir.exists()

def show_status():
    """Show current system status and reset options."""
    print_banner()
    
    if not check_golden_state_exists():
        print("❌ CRITICAL ERROR: Golden state backup not found!")
        print("   Please run: python system_restore.py golden")
        print("   to create a new golden state backup first.")
        return False
    
    print("✅ Golden state backup found")
    print()
    print("📋 WHAT THIS RESET WILL DO:")
    print("   • Restore all critical source files")
    print("   • Reset GUI to working configuration") 
    print("   • Restore data client with Alpaca & YFinance support")
    print("   • Reset configuration files")
    print("   • Preserve your .env credentials")
    print()
    print("🎯 AFTER RESET YOU'LL HAVE:")
    print("   • ✅ Working GUI with real data integration")
    print("   • ✅ YFinance data provider functional")
    print("   • ✅ Alpaca data provider functional")
    print("   • ✅ Auto-detection of credentials from .env")
    print("   • ✅ Real-time data streaming")
    print()
    print("🚀 TO PERFORM RESET:")
    print("   python emergency_reset.py --reset")
    print()
    print("⚡ TO FORCE RESET (no confirmation):")
    print("   python emergency_reset.py --force")
    
    return True

def perform_reset(force=False):
    """Perform the emergency reset."""
    print_banner()
    
    if not check_golden_state_exists():
        print("❌ CRITICAL ERROR: Golden state backup not found!")
        return False
    
    if not force:
        print("⚠️  WARNING: This will overwrite your current files!")
        print("   Make sure you have any important changes backed up.")
        print()
        response = input("Continue with reset? (type 'YES' to confirm): ")
        if response != "YES":
            print("❌ Reset cancelled.")
            return False
    
    print("🔄 Starting emergency reset...")
    
    try:
        # Use the system restore manager
        from system_restore import SystemRestoreManager
        
        manager = SystemRestoreManager()
        success = manager.restore_golden_state(confirm=True)
        
        if success:
            print()
            print("🎉" * 20)
            print("🎉  EMERGENCY RESET SUCCESSFUL!  🎉")
            print("🎉" * 20)
            print()
            print("✅ System restored to golden working state")
            print()
            print("🚀 NEXT STEPS:")
            print("   1. Test data providers: python test_gui_data.py")
            print("   2. Start GUI: cd gui && python run_gui.py")
            print("   3. Visit: http://localhost:8504")
            print()
            print("💡 Your .env credentials are preserved")
            print("💡 All data providers should now work correctly")
            
            return True
        else:
            print("❌ Reset failed! Check error messages above.")
            return False
            
    except Exception as e:
        print(f"❌ Reset failed with error: {e}")
        print()
        print("🆘 MANUAL RECOVERY STEPS:")
        print("   1. Run: python system_restore.py list")
        print("   2. Run: python system_restore.py restore-golden --confirm") 
        print("   3. Check: python system_restore.py validate")
        
        return False

def main():
    """Main function."""
    if len(sys.argv) == 1:
        # No arguments - show status
        show_status()
    elif "--reset" in sys.argv:
        # Perform reset with confirmation
        perform_reset(force=False)
    elif "--force" in sys.argv:
        # Force reset without confirmation
        perform_reset(force=True)
    elif "--help" in sys.argv or "-h" in sys.argv:
        print(__doc__)
    else:
        print("❌ Unknown option. Use --help for usage information.")

if __name__ == "__main__":
    main()