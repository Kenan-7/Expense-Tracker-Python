#!/usr/bin/env python3
"""
CLI Expense Tracker
A simple command-line expense tracking application using CSV for data storage.
"""

import argparse
import csv
import datetime
import os
import sys
from typing import List, Dict, Optional


class ExpenseTracker:
    """Main expense tracker class handling CSV operations and data management."""
    
    def __init__(self, csv_file: str = "expenses.csv"):
        """Initialize the expense tracker with CSV file path."""
        self.csv_file = csv_file
        self.fieldnames = ["date", "amount", "category", "description"]
        self._ensure_csv_exists()
    
    def _ensure_csv_exists(self):
        """Create CSV file with headers if it doesn't exist."""
        if not os.path.exists(self.csv_file):
            with open(self.csv_file, 'w', newline='', encoding='utf-8') as file:
                writer = csv.DictWriter(file, fieldnames=self.fieldnames)
                writer.writeheader()
    
    def add_expense(self, amount: float, category: str, description: str = ""):
        """Add a new expense to the CSV file."""
        expense = {
            "date": datetime.date.today().isoformat(),
            "amount": amount,
            "category": category.lower().strip(),
            "description": description.strip()
        }
        
        with open(self.csv_file, 'a', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=self.fieldnames)
            writer.writerow(expense)
        
        print(f"✅ Added expense: ${amount:.2f} for {category}")
    
    def list_expenses(self, category: Optional[str] = None, 
                     start_date: Optional[str] = None, 
                     end_date: Optional[str] = None,
                     limit: Optional[int] = None):
        """List expenses with optional filtering."""
        expenses = self._load_expenses()
        
        # Apply filters
        if category:
            expenses = [e for e in expenses if e["category"].lower() == category.lower()]
        
        if start_date:
            expenses = [e for e in expenses if e["date"] >= start_date]
        
        if end_date:
            expenses = [e for e in expenses if e["date"] <= end_date]
        
        # Sort by date (newest first)
        expenses.sort(key=lambda x: x["date"], reverse=True)
        
        # Apply limit
        if limit:
            expenses = expenses[:limit]
        
        if not expenses:
            print("No expenses found matching your criteria.")
            return
        
        print(f"\n📋 Expenses ({len(expenses)} found):")
        print("-" * 80)
        print(f"{'Date':<12} {'Amount':<10} {'Category':<15} {'Description':<30}")
        print("-" * 80)
        
        total = 0
        for expense in expenses:
            amount = float(expense["amount"])
            total += amount
            print(f"{expense['date']:<12} ${amount:<9.2f} {expense['category']:<15} {expense['description']:<30}")
        
        print("-" * 80)
        print(f"{'TOTAL':<12} ${total:<9.2f}")
    
    def get_totals_by_category(self, start_date: Optional[str] = None, 
                             end_date: Optional[str] = None):
        """Calculate total expenses by category."""
        expenses = self._load_expenses()
        
        # Apply date filters
        if start_date:
            expenses = [e for e in expenses if e["date"] >= start_date]
        if end_date:
            expenses = [e for e in expenses if e["date"] <= end_date]
        
        category_totals = {}
        for expense in expenses:
            category = expense["category"]
            amount = float(expense["amount"])
            category_totals[category] = category_totals.get(category, 0) + amount
        
        if not category_totals:
            print("No expenses found for the specified period.")
            return
        
        print(f"\n💰 Expenses by Category:")
        print("-" * 40)
        
        # Sort by amount (highest first)
        sorted_categories = sorted(category_totals.items(), key=lambda x: x[1], reverse=True)
        
        total_all = 0
        for category, total in sorted_categories:
            total_all += total
            print(f"{category:<20} ${total:>10.2f}")
        
        print("-" * 40)
        print(f"{'TOTAL':<20} ${total_all:>10.2f}")
    
    def get_monthly_report(self, year: int, month: int):
        """Generate a monthly expense report."""
        start_date = f"{year}-{month:02d}-01"
        
        # Calculate last day of month
        if month == 12:
            next_month = datetime.date(year + 1, 1, 1)
        else:
            next_month = datetime.date(year, month + 1, 1)
        end_date = (next_month - datetime.timedelta(days=1)).isoformat()
        
        expenses = self._load_expenses()
        monthly_expenses = [e for e in expenses if start_date <= e["date"] <= end_date]
        
        if not monthly_expenses:
            print(f"No expenses found for {datetime.date(year, month, 1).strftime('%B %Y')}")
            return
        
        print(f"\n📊 Monthly Report: {datetime.date(year, month, 1).strftime('%B %Y')}")
        print("=" * 50)
        
        # Daily breakdown
        daily_totals = {}
        category_totals = {}
        total_amount = 0
        
        for expense in monthly_expenses:
            date = expense["date"]
            amount = float(expense["amount"])
            category = expense["category"]
            
            daily_totals[date] = daily_totals.get(date, 0) + amount
            category_totals[category] = category_totals.get(category, 0) + amount
            total_amount += amount
        
        print(f"Total Expenses: ${total_amount:.2f}")
        print(f"Average Daily: ${total_amount / len(daily_totals):.2f}")
        print(f"Days with Expenses: {len(daily_totals)}")
        
        print(f"\n📈 Top Categories:")
        sorted_categories = sorted(category_totals.items(), key=lambda x: x[1], reverse=True)
        for category, total in sorted_categories[:5]:
            percentage = (total / total_amount) * 100
            print(f"  {category:<15} ${total:>8.2f} ({percentage:>5.1f}%)")
    
    def _load_expenses(self) -> List[Dict[str, str]]:
        """Load all expenses from CSV file."""
        expenses = []
        try:
            with open(self.csv_file, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                expenses = list(reader)
        except FileNotFoundError:
            print(f"Error: Could not find {self.csv_file}")
        except Exception as e:
            print(f"Error reading expenses: {e}")
        
        return expenses


def create_charts(tracker: ExpenseTracker, year: int, month: int):
    """Create simple charts using matplotlib (stretch goal)."""
    try:
        import matplotlib.pyplot as plt
        import matplotlib.dates as mdates
    except ImportError:
        print("❌ matplotlib not available. Install with: pip install matplotlib")
        return
    
    start_date = f"{year}-{month:02d}-01"
    if month == 12:
        next_month = datetime.date(year + 1, 1, 1)
    else:
        next_month = datetime.date(year, month + 1, 1)
    end_date = (next_month - datetime.timedelta(days=1)).isoformat()
    
    expenses = tracker._load_expenses()
    monthly_expenses = [e for e in expenses if start_date <= e["date"] <= end_date]
    
    if not monthly_expenses:
        print(f"No expenses found for {datetime.date(year, month, 1).strftime('%B %Y')}")
        return
    
    # Prepare data
    category_totals = {}
    for expense in monthly_expenses:
        category = expense["category"]
        amount = float(expense["amount"])
        category_totals[category] = category_totals.get(category, 0) + amount
    
    # Create pie chart
    plt.figure(figsize=(10, 6))
    
    plt.subplot(1, 2, 1)
    categories = list(category_totals.keys())
    amounts = list(category_totals.values())
    colors = plt.cm.Set3(range(len(categories)))
    
    plt.pie(amounts, labels=categories, autopct='%1.1f%%', colors=colors)
    plt.title(f'Expenses by Category\n{datetime.date(year, month, 1).strftime("%B %Y")}')
    
    # Create bar chart
    plt.subplot(1, 2, 2)
    plt.bar(categories, amounts, color=colors)
    plt.title(f'Expense Amounts by Category\n{datetime.date(year, month, 1).strftime("%B %Y")}')
    plt.xlabel('Category')
    plt.ylabel('Amount ($)')
    plt.xticks(rotation=45)
    
    plt.tight_layout()
    plt.savefig(f'expense_report_{year}_{month:02d}.png', dpi=300, bbox_inches='tight')
    print(f"📊 Charts saved as 'expense_report_{year}_{month:02d}.png'")
    plt.show()


def main():
    """Main CLI interface."""
    parser = argparse.ArgumentParser(
        description="CLI Expense Tracker - Track your expenses with CSV storage",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python expense_tracker.py add 25.50 food "Lunch at restaurant"
  python expense_tracker.py list
  python expense_tracker.py list --category food --limit 5
  python expense_tracker.py totals
  python expense_tracker.py totals --start-date 2024-01-01
  python expense_tracker.py monthly 2024 1
  python expense_tracker.py charts 2024 1
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Add expense command
    add_parser = subparsers.add_parser('add', help='Add a new expense')
    add_parser.add_argument('amount', type=float, help='Expense amount')
    add_parser.add_argument('category', help='Expense category')
    add_parser.add_argument('description', nargs='?', default='', help='Expense description')
    
    # List expenses command
    list_parser = subparsers.add_parser('list', help='List expenses')
    list_parser.add_argument('--category', help='Filter by category')
    list_parser.add_argument('--start-date', help='Filter from date (YYYY-MM-DD)')
    list_parser.add_argument('--end-date', help='Filter to date (YYYY-MM-DD)')
    list_parser.add_argument('--limit', type=int, help='Limit number of results')
    
    # Totals command
    totals_parser = subparsers.add_parser('totals', help='Show totals by category')
    totals_parser.add_argument('--start-date', help='Filter from date (YYYY-MM-DD)')
    totals_parser.add_argument('--end-date', help='Filter to date (YYYY-MM-DD)')
    
    # Monthly report command
    monthly_parser = subparsers.add_parser('monthly', help='Generate monthly report')
    monthly_parser.add_argument('year', type=int, help='Year (e.g., 2024)')
    monthly_parser.add_argument('month', type=int, help='Month (1-12)')
    
    # Charts command
    charts_parser = subparsers.add_parser('charts', help='Generate expense charts')
    charts_parser.add_argument('year', type=int, help='Year (e.g., 2024)')
    charts_parser.add_argument('month', type=int, help='Month (1-12)')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    tracker = ExpenseTracker()
    
    try:
        if args.command == 'add':
            tracker.add_expense(args.amount, args.category, args.description)
        
        elif args.command == 'list':
            tracker.list_expenses(args.category, args.start_date, args.end_date, args.limit)
        
        elif args.command == 'totals':
            tracker.get_totals_by_category(args.start_date, args.end_date)
        
        elif args.command == 'monthly':
            if not (1 <= args.month <= 12):
                print("❌ Month must be between 1 and 12")
                return
            tracker.get_monthly_report(args.year, args.month)
        
        elif args.command == 'charts':
            if not (1 <= args.month <= 12):
                print("❌ Month must be between 1 and 12")
                return
            create_charts(tracker, args.year, args.month)
    
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    main()

