#!/usr/bin/env python3
"""
Demo script for the CLI Expense Tracker
This script demonstrates the main functionality with sample data.
"""

import subprocess
import sys
import os

def run_command(cmd):
    """Run a command and print the output."""
    print(f"$ {cmd}")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print(result.stderr)
    except Exception as e:
        print(f"Error running command: {e}")
    print()

def main():
    """Run demo commands."""
    print("🚀 CLI Expense Tracker Demo")
    print("=" * 50)
    
    # Check if expense_tracker.py exists
    if not os.path.exists("expense_tracker.py"):
        print("❌ expense_tracker.py not found. Please run this demo from the project directory.")
        return
    
    # Add some sample expenses
    print("📝 Adding sample expenses...")
    sample_expenses = [
        "python3 expense_tracker.py add 25.50 food 'Lunch at restaurant'",
        "python3 expense_tracker.py add 15.00 transport 'Bus fare'",
        "python3 expense_tracker.py add 100.00 groceries 'Weekly shopping'",
        "python3 expense_tracker.py add 5.50 coffee 'Morning coffee'",
        "python3 expense_tracker.py add 12.00 food 'Sandwich'",
        "python3 expense_tracker.py add 3.00 transport 'Metro ticket'",
        "python3 expense_tracker.py add 50.00 entertainment 'Movie tickets'",
        "python3 expense_tracker.py add 8.50 food 'Dinner'"
    ]
    
    for cmd in sample_expenses:
        run_command(cmd)
    
    # List all expenses
    print("📋 Listing all expenses...")
    run_command("python3 expense_tracker.py list")
    
    # List food expenses only
    print("🍕 Listing food expenses only...")
    run_command("python3 expense_tracker.py list --category food")
    
    # Show totals by category
    print("💰 Showing totals by category...")
    run_command("python3 expense_tracker.py totals")
    
    # Show monthly report (current month)
    import datetime
    now = datetime.datetime.now()
    print(f"📊 Showing monthly report for {now.year} {now.month}...")
    run_command(f"python3 expense_tracker.py monthly {now.year} {now.month}")
    
    print("✅ Demo completed!")
    print("\nTry these commands yourself:")
    print("- python3 expense_tracker.py --help")
    print("- python3 expense_tracker.py add 10.00 misc 'Test expense'")
    print("- python3 expense_tracker.py list --limit 5")

if __name__ == "__main__":
    main()
