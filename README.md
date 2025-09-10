# CLI Expense Tracker

A beginner-friendly command-line expense tracking application that stores data in CSV format. Perfect for learning Python CLI development and data management.

## Features

### Core Features ✅
- **Add Expenses**: Record new expenses with amount, category, and description
- **List Expenses**: View all expenses with optional filtering
- **Filter Expenses**: Filter by category, date range, or limit results
- **Totals by Category**: Calculate total spending by category
- **Totals by Date**: Filter totals by date ranges

### Stretch Goals 🚀
- **Monthly Reports**: Detailed monthly expense analysis
- **Charts**: Visual expense charts using matplotlib

## Installation

1. Clone or download this project
2. Install optional dependencies (for charts):
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Commands

#### Add an Expense
```bash
python expense_tracker.py add 25.50 food "Lunch at restaurant"
python expense_tracker.py add 15.00 transport "Bus fare"
python expense_tracker.py add 100.00 groceries "Weekly shopping"
```

#### List Expenses
```bash
# List all expenses
python expense_tracker.py list

# Filter by category
python expense_tracker.py list --category food

# Filter by date range
python expense_tracker.py list --start-date 2024-01-01 --end-date 2024-01-31

# Limit results
python expense_tracker.py list --limit 10
```

#### View Totals by Category
```bash
# All time totals
python expense_tracker.py totals

# Totals for specific date range
python expense_tracker.py totals --start-date 2024-01-01 --end-date 2024-01-31
```

#### Generate Monthly Report
```bash
python expense_tracker.py monthly 2024 1  # January 2024
python expense_tracker.py monthly 2024 12 # December 2024
```

#### Generate Charts (requires matplotlib)
```bash
python expense_tracker.py charts 2024 1  # Generate charts for January 2024
```

### Help
```bash
python expense_tracker.py --help
python expense_tracker.py add --help
python expense_tracker.py list --help
```

## Data Storage

Expenses are stored in `expenses.csv` with the following format:
```csv
date,amount,category,description
2024-01-15,25.50,food,Lunch at restaurant
2024-01-15,15.00,transport,Bus fare
2024-01-16,100.00,groceries,Weekly shopping
```

## Example Workflow

1. **Start tracking expenses**:
   ```bash
   python expense_tracker.py add 5.50 coffee "Morning coffee"
   python expense_tracker.py add 12.00 lunch "Sandwich"
   python expense_tracker.py add 3.00 transport "Metro ticket"
   ```

2. **Review your expenses**:
   ```bash
   python expense_tracker.py list
   ```

3. **Check spending by category**:
   ```bash
   python expense_tracker.py totals
   ```

4. **Generate monthly report**:
   ```bash
   python expense_tracker.py monthly 2024 1
   ```

5. **Create visual charts** (if matplotlib is installed):
   ```bash
   python expense_tracker.py charts 2024 1
   ```

## Project Structure

```
expense_tracker.py    # Main application
requirements.txt      # Dependencies
README.md            # This file
expenses.csv         # Data file (created automatically)
```

## Learning Objectives

This project demonstrates:

- **Command-line interfaces** with `argparse`
- **CSV file handling** for data persistence
- **Date/time operations** with `datetime`
- **Data filtering and aggregation**
- **Object-oriented programming** with classes
- **Error handling** and user feedback
- **Optional dependencies** and graceful degradation

## Extending the Project

Ideas for further development:

- Add expense editing and deletion
- Implement budget tracking
- Add data export to other formats
- Create web interface
- Add expense categories management
- Implement data validation
- Add expense search functionality
- Create backup/restore features

## Requirements

- Python 3.6+
- matplotlib (optional, for charts)

## License

This project is open source and available under the MIT License.

