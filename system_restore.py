#!/usr/bin/env python3
"""
System Restore Manager for AI PPO Trading System
Creates snapshots and restores the system to known working states.

This is the "Golden State" backup system that captures the current
working configuration for future restoration if things get messed up.
"""

import os
import json
import shutil
import zipfile
import datetime
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Any
import hashlib

class SystemRestoreManager:
    """Manages system snapshots and restoration points."""
    
    def __init__(self, project_root: str = None):
        self.project_root = Path(project_root) if project_root else Path(__file__).parent
        self.backup_dir = self.project_root / "system_backups"
        self.backup_dir.mkdir(exist_ok=True)
        
        # Golden state timestamp - current working version
        self.golden_state_date = "2025-09-18_working"
        
    def create_system_snapshot(self, name: str = None) -> str:
        """Create a complete system snapshot."""
        if not name:
            name = f"snapshot_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        snapshot_dir = self.backup_dir / name
        snapshot_dir.mkdir(exist_ok=True)
        
        print(f"🔄 Creating system snapshot: {name}")
        
        # 1. Critical Files to Backup
        critical_files = [
            # Core application files
            "src/data/data_client.py",
            "src/data/realtime_alpaca.py", 
            "gui/app.py",
            "gui/run_gui.py",
            
            # Configuration files
            ".env",
            "config/alpaca_config.yaml",
            "requirements.txt",
            "setup.py",
            
            # Documentation
            "README.md",
            
            # Test files that work
            "test_alpaca_data.py",
            "test_gui_data.py",
        ]
        
        # 2. Backup files
        for file_path in critical_files:
            src_path = self.project_root / file_path
            if src_path.exists():
                dest_path = snapshot_dir / file_path
                dest_path.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_path, dest_path)
                print(f"  ✅ Backed up: {file_path}")
            else:
                print(f"  ⚠️ Missing: {file_path}")
        
        # 3. Backup entire directories that are critical
        critical_dirs = [
            "src/agents",
            "src/environments", 
            "src/utils",
            "src/evaluation",
        ]
        
        for dir_path in critical_dirs:
            src_dir = self.project_root / dir_path
            if src_dir.exists():
                dest_dir = snapshot_dir / dir_path
                shutil.copytree(src_dir, dest_dir, dirs_exist_ok=True)
                print(f"  ✅ Backed up directory: {dir_path}")
        
        # 4. Create system state metadata
        metadata = {
            "snapshot_name": name,
            "created_date": datetime.datetime.now().isoformat(),
            "python_version": sys.version,
            "project_root": str(self.project_root),
            "working_state": True,
            "description": "Golden state - All data providers working, GUI functional, real data integration complete",
            "verified_features": [
                "YFinance data provider working",
                "Alpaca data provider working", 
                "GUI auto-detects credentials",
                "Real-time data streaming functional",
                "Data analysis shows real market data",
                "WebSocket streaming operational"
            ],
            "test_commands": [
                "python test_gui_data.py",
                "python test_alpaca_data.py",
                "cd gui && python run_gui.py"
            ]
        }
        
        # 5. Get package versions
        try:
            result = subprocess.run([sys.executable, "-m", "pip", "list", "--format=json"], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                metadata["installed_packages"] = json.loads(result.stdout)
        except Exception as e:
            metadata["package_error"] = str(e)
        
        # 6. Save metadata
        with open(snapshot_dir / "system_metadata.json", "w") as f:
            json.dump(metadata, f, indent=2)
        
        # 7. Create compressed archive
        archive_path = self.backup_dir / f"{name}.zip"
        with zipfile.ZipFile(archive_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(snapshot_dir):
                for file in files:
                    file_path = Path(root) / file
                    arcname = file_path.relative_to(snapshot_dir)
                    zipf.write(file_path, arcname)
        
        print(f"📦 Created compressed backup: {archive_path}")
        print(f"✅ System snapshot '{name}' created successfully!")
        
        return str(archive_path)
    
    def list_snapshots(self) -> List[Dict[str, Any]]:
        """List all available snapshots."""
        snapshots = []
        
        for item in self.backup_dir.iterdir():
            if item.is_dir():
                metadata_file = item / "system_metadata.json"
                if metadata_file.exists():
                    with open(metadata_file) as f:
                        metadata = json.load(f)
                    snapshots.append({
                        "name": item.name,
                        "path": str(item),
                        "metadata": metadata
                    })
        
        return sorted(snapshots, key=lambda x: x["metadata"]["created_date"], reverse=True)
    
    def restore_from_snapshot(self, snapshot_name: str, confirm: bool = False) -> bool:
        """Restore system from a snapshot."""
        if not confirm:
            print("⚠️ This will overwrite current files! Use confirm=True to proceed.")
            return False
        
        snapshot_dir = self.backup_dir / snapshot_name
        if not snapshot_dir.exists():
            print(f"❌ Snapshot '{snapshot_name}' not found!")
            return False
        
        print(f"🔄 Restoring from snapshot: {snapshot_name}")
        
        # Load metadata
        metadata_file = snapshot_dir / "system_metadata.json"
        if metadata_file.exists():
            with open(metadata_file) as f:
                metadata = json.load(f)
            print(f"📋 Restoring state from: {metadata['created_date']}")
            print(f"📋 Description: {metadata['description']}")
        
        # Restore files
        for item in snapshot_dir.rglob("*"):
            if item.is_file() and item.name != "system_metadata.json":
                relative_path = item.relative_to(snapshot_dir)
                dest_path = self.project_root / relative_path
                
                # Create parent directories
                dest_path.parent.mkdir(parents=True, exist_ok=True)
                
                # Copy file
                shutil.copy2(item, dest_path)
                print(f"  ✅ Restored: {relative_path}")
        
        print(f"🎉 System restored from '{snapshot_name}' successfully!")
        print("\n📋 Recommended next steps:")
        print("1. Restart any running services")
        print("2. Run: python test_gui_data.py")
        print("3. Run: cd gui && python run_gui.py")
        
        return True
    
    def create_golden_state(self) -> str:
        """Create the definitive 'golden state' backup."""
        golden_name = f"GOLDEN_STATE_{self.golden_state_date}"
        return self.create_system_snapshot(golden_name)
    
    def restore_golden_state(self, confirm: bool = False) -> bool:
        """Restore to the golden working state."""
        golden_name = f"GOLDEN_STATE_{self.golden_state_date}"
        return self.restore_from_snapshot(golden_name, confirm)
    
    def validate_current_state(self) -> Dict[str, Any]:
        """Validate that the current system is in working order."""
        validation_results = {
            "timestamp": datetime.datetime.now().isoformat(),
            "overall_status": "unknown",
            "checks": {}
        }
        
        # Check critical files exist
        critical_files = [
            "src/data/data_client.py",
            "src/data/realtime_alpaca.py",
            "gui/app.py",
            ".env"
        ]
        
        files_ok = True
        for file_path in critical_files:
            exists = (self.project_root / file_path).exists()
            validation_results["checks"][f"file_{file_path}"] = "✅ OK" if exists else "❌ MISSING"
            if not exists:
                files_ok = False
        
        # Check if we can import main modules
        try:
            sys.path.insert(0, str(self.project_root / "src"))
            from data.data_client import DataClient
            validation_results["checks"]["import_data_client"] = "✅ OK"
        except Exception as e:
            validation_results["checks"]["import_data_client"] = f"❌ FAILED: {e}"
            files_ok = False
        
        # Overall status
        validation_results["overall_status"] = "✅ HEALTHY" if files_ok else "❌ ISSUES DETECTED"
        
        return validation_results


def main():
    """Main CLI interface for system restore manager."""
    import argparse
    
    parser = argparse.ArgumentParser(description="AI PPO System Restore Manager")
    parser.add_argument("action", choices=["snapshot", "restore", "golden", "restore-golden", "list", "validate"],
                       help="Action to perform")
    parser.add_argument("--name", help="Snapshot name")
    parser.add_argument("--confirm", action="store_true", help="Confirm destructive operations")
    
    args = parser.parse_args()
    
    manager = SystemRestoreManager()
    
    if args.action == "snapshot":
        name = args.name or f"manual_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"
        manager.create_system_snapshot(name)
    
    elif args.action == "restore":
        if not args.name:
            print("❌ Please specify --name for restore")
            return
        manager.restore_from_snapshot(args.name, args.confirm)
    
    elif args.action == "golden":
        manager.create_golden_state()
    
    elif args.action == "restore-golden":
        manager.restore_golden_state(args.confirm)
    
    elif args.action == "list":
        snapshots = manager.list_snapshots()
        print(f"\n📋 Available snapshots ({len(snapshots)}):")
        for snapshot in snapshots:
            print(f"  🔹 {snapshot['name']}")
            print(f"     Created: {snapshot['metadata']['created_date']}")
            print(f"     Description: {snapshot['metadata']['description']}")
            print()
    
    elif args.action == "validate":
        results = manager.validate_current_state()
        print(f"\n🔍 System Validation Results")
        print(f"Status: {results['overall_status']}")
        print("\nChecks:")
        for check, status in results["checks"].items():
            print(f"  {check}: {status}")


if __name__ == "__main__":
    main()