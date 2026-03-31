# Stock Trading Platform

A comprehensive Object-Oriented Python application that simulates a basic stock trading environment with market simulation, buy/sell operations, portfolio tracking, and persistent data storage.

## Features

### 🎯 Core Features
- **Market Simulation**: Realistic stock price movements with configurable volatility
- **Buy/Sell Operations**: Execute trades with transaction tracking and fees
- **Portfolio Management**: Track holdings, cash, and portfolio value
- **Performance Tracking**: Monitor gains/losses over time
- **User Management**: Multiple users with separate accounts and portfolios
- **Data Persistence**: Save/load user portfolios and market states to JSON files
- **Market Shocks**: Simulate market crashes or rallies

### 💻 Architecture

#### Object-Oriented Design
The platform uses a comprehensive OOP structure:

- **`Stock`**: Represents individual stocks with price tracking
- **`User`**: Represents trader accounts with account info
- **`Portfolio`**: Manages holdings, cash, and transactions
- **`Transaction`**: Records buy/sell operations with fees
- **`MarketSimulator`**: Simulates realistic market movements
- **`DataManager`**: Handles persistence to JSON files
- **`StockTradingPlatform`**: Main platform orchestrating all components

## Project Structure

```
stock trading platform/
├── stock.py                    # Stock class
├── user.py                     # User class
├── portfolio.py                # Portfolio class
├── transaction.py              # Transaction class
├── market_simulator.py         # Market simulation logic
├── data_manager.py             # File persistence
├── stock_trading_platform.py   # Main platform & CLI
├── interactive_cli.py          # Interactive CLI interface
├── README.md                   # This file
└── data/                       # Saved data directory (created at runtime)
    ├── user_*.json             # User portfolio data
    ├── transactions_*.json     # Transaction history
    ├── performance_*.json      # Performance history
    └── market_state.json       # Market snapshot
```

## Usage

### Quick Start - Automated Demo

Run the automated demo to see the platform in action:

```bash
python stock_trading_platform.py
```

This will:
1. Initialize a market with 10 stocks
2. Create two users (Alice and Bob)
3. Execute buy/sell transactions
4. Simulate market movements
5. Run a 15-day trading simulation
6. Display performance metrics
7. Save all data to disk

### Interactive CLI

For an interactive experience:

```bash
python interactive_cli.py
```

Menu options:
1. Initialize market
2. Create new user account
3. Login to account
4. View market data with live prices
5. View your portfolio summary
6. Buy stocks
7. Sell stocks
8. View transaction history
9. Simulate trading over multiple days
10. Trigger market shock events
11. Save data to disk
12. View performance summary

## Class Documentation

### Stock Class
```python
from stock import Stock

# Create a stock
stock = Stock("AAPL", "Apple Inc.", 150.00)

# Update price
stock.update_price(155.00)

# Get performance metrics
change_percent = stock.get_change_percent()
print(stock)  # Formatted output
```

### User Class
```python
from user import User

# Create user
user = User("user_001", "Alice Johnson", "alice@example.com", 100000)

# Account info
info = user.get_account_info()
```

### Portfolio Class
```python
from portfolio import Portfolio

# Create portfolio
portfolio = Portfolio(cash=100000)

# Buy stocks
transaction = portfolio.buy_stock(stock, quantity=10)

# Sell stocks
transaction = portfolio.sell_stock(stock, quantity=5)

# Get metrics
value = portfolio.get_portfolio_value(stocks_dict)
gain_loss = portfolio.get_total_gain_loss(stocks_dict)
holdings = portfolio.get_holdings_summary(stocks_dict)
```

### MarketSimulator Class
```python
from market_simulator import MarketSimulator

simulator = MarketSimulator(seed=42)

# Create market with stocks
stocks = MarketSimulator.create_market({
    'AAPL': ('Apple Inc.', 150.00),
    'MSFT': ('Microsoft Corp.', 380.00)
})

# Update prices - simulate one market cycle
simulator.market_update(stocks)

# Multiple cycles
simulator.bulk_market_update(stocks, cycles=10)

# Market shock
simulator.create_market_shock(stocks, shock_percent=-5.0)

# Get market stats
stats = simulator.get_market_stats(stocks)
```

### DataManager Class
```python
from data_manager import DataManager

dm = DataManager(data_dir='data')

# Save data
dm.save_user_portfolio(user)
dm.save_market_state(stocks)
dm.save_transactions(user)
dm.save_performance_history(user, history_list)

# Load data
stocks = dm.load_market_state()

# Get file info
files = dm.list_saved_users()
info = dm.get_file_info()
```

## Sample Data

### Market Data Output
```
MARKET DATA
==================================================
Symbol  Name                    Price          Change
AAPL    Apple Inc.             $150.50       +2.33%
GOOGL   Alphabet Inc.          $138.75       -1.00%
MSFT    Microsoft Corp.        $382.10       +0.55%
```

### Portfolio Summary
```
PORTFOLIO: Alice Johnson
==================================================
Cash Available:        $    78,500.00
Stock Holdings Value:  $    21,500.00
Total Portfolio Value: $   100,000.00
Initial Investment:    $   100,000.00
==================================================
Gain/Loss:             $         0.00 (+0.00%)
```

### Transaction History
```
RECENT TRANSACTIONS
==================================================
ID         Type    Symbol  Qty      Price      Total      Time
TXN_000001 BUY     AAPL      10    $150.00 $1,500.00    2024-12-15 10:30:45
TXN_000002 BUY     GOOGL      5    $140.00    $700.00    2024-12-15 10:35:12
TXN_000003 SELL    AAPL       3    $152.00    $456.00    2024-12-15 11:15:30
```

## Performance Tracking

The platform tracks portfolio performance over time:

```python
# Get performance snapshot
perf = portfolio.get_performance_history(stocks)
# Returns:
{
    'cash': 78500.00,
    'stock_value': 21500.00,
    'total_value': 100000.00,
    'total_gain_loss': 0.00,
    'total_gain_loss_percent': 0.00,
    'timestamp': '2024-12-15T10:30:45.123456'
}
```

## Fee Structure

- **Buy Orders**: 0.1% fee on order value
- **Sell Orders**: 0.1% fee on order proceeds

Example:
- Buy 10 shares @ $100 = $1,000 + $1 fee = $1,001 total cost
- Sell 10 shares @ $100 = $1,000 - $1 fee = $999 net proceeds

## Data Persistence

All data is saved as JSON files in the `data/` directory:

```json
// user_user_001.json
{
  "user_id": "user_001",
  "name": "Alice Johnson",
  "email": "alice@example.com",
  "portfolio": {
    "cash": 78500.00,
    "initial_cash": 100000.00,
    "holdings": {
      "AAPL": 10,
      "GOOGL": 5
    },
    "transactions": [...]
  }
}
```

## Market Simulation Details

### Price Movement Algorithm
- **Random Walk**: Prices follow random walk with small steps
- **Drift**: Slight upward bias (0.05% per cycle) to simulate long-term growth
- **Volatility**: Different stocks have different volatility levels
  - Tech stocks (NVDA, TSLA, META): 3% volatility
  - Regular stocks: 2% volatility
  - Utilities (PG): 1% volatility

### Reproducibility
Initialize simulator with a seed for reproducible results:
```python
simulator = MarketSimulator(seed=42)
```

## Error Handling

The platform includes comprehensive error handling:

```python
try:
    portfolio.buy_stock(stock, quantity)
except ValueError as e:
    print(f"Trade failed: {e}")
    # Reasons: insufficient funds, invalid quantity
```

## Future Enhancements

- Database support (SQLite/PostgreSQL)
- Stock dividends and splits
- Limit orders and stop losses
- Technical analysis indicators
- Real-time API integration
- Web interface with Flask/Django
- Advanced portfolio analytics
- Risk metrics (Sharpe ratio, beta)
- Multi-threaded simulations
- Backtesting engine

## Requirements

- Python 3.7+
- No external dependencies required

## License

MIT License - Feel free to use this for educational purposes.

## Author

Created as a comprehensive example of Object-Oriented Programming in Python with practical trading concepts.

---

**Note**: This is a simulation for educational purposes. Real trading involves actual financial risk and requires proper licensing and compliance.
