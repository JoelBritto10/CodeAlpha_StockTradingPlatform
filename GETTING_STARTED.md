# Getting Started Guide - Stock Trading Platform

## Quick Start (2 minutes)

### 1. Run the Automated Demo
```bash
python stock_trading_platform.py
```

This will automatically:
- Create a simulated market with 10 stocks
- Create 2 trader accounts
- Execute buy/sell transactions
- Simulate market movements
- Display performance metrics
- Save all data to JSON files

### 2. Try Interactive Trading
```bash
python interactive_cli.py
```

This gives you a menu-driven interface to:
- Create your own user accounts
- Buy and sell stocks
- View real-time portfolio updates
- Simulate trading over multiple days
- Trigger market events

### 3. Run Examples
```bash
python examples.py
```

Explore 7 different usage examples:
1. Basic trading operations
2. Market simulation mechanics
3. Portfolio performance tracking
4. Market crash scenarios
5. Multi-user trading strategies
6. Data persistence
7. Transaction fee analysis

## File Structure

```
stock trading platform/
│
├── Core Classes
│   ├── stock.py                      # Stock class with price tracking
│   ├── user.py                       # User account class
│   ├── portfolio.py                  # Portfolio management
│   ├── transaction.py                # Transaction/order class
│
├── Business Logic
│   ├── market_simulator.py           # Market simulation engine
│   ├── data_manager.py               # File I/O & persistence
│
├── Applications
│   ├── stock_trading_platform.py     # Main platform & demo
│   ├── interactive_cli.py            # Interactive menu CLI
│   ├── examples.py                   # Usage examples
│
├── Documentation
│   ├── README.md                     # Full documentation
│   ├── GETTING_STARTED.md            # This file
│
└── data/                             # Persistent storage (auto-created)
    ├── user_*.json                   # User portfolios
    ├── transactions_*.json           # Transaction history
    ├── performance_*.json            # Performance tracking
    └── market_state.json             # Market snapshot
```

## Key Concepts

### Object-Oriented Design

**Stock**: Represents a tradeable security
```python
stock = Stock("AAPL", "Apple Inc.", 150.00)
stock.update_price(155.00)
print(stock.get_change_percent())  # Returns percentage change
```

**Portfolio**: Manages a trader's holdings and cash
```python
portfolio = Portfolio(cash=100000)
portfolio.buy_stock(stock, quantity=10)
portfolio.sell_stock(stock, quantity=5)
value = portfolio.get_portfolio_value(stocks_dict)
```

**User**: Represents a trader account
```python
user = User("user_001", "Alice", "alice@example.com", 100000)
user.portfolio.buy_stock(stock, 10)
```

**Transaction**: Records every trade
```python
# Transaction includes ID, type, quantity, price, fees, timestamp
transaction.transaction_id  # "TXN_000001"
transaction.transaction_type  # BUY or SELL
transaction.total_value  # Order value without fees
transaction.get_fees()  # 0.1% fee calculation
```

### Market Simulation

**Random Walk Model**
- Prices follow random walk with small daily steps
- Slight upward drift simulates long-term growth
- Different volatility for different stock types

**Stock Categories**
- Tech stocks (NVDA, TSLA, META): 3% volatility
- Regular stocks (AAPL, MSFT, JPM): 2% volatility
- Utilities (PG): 1% volatility

**Market Events**
```python
# Normal market cycle
simulator.market_update(stocks)

# Multiple cycles
simulator.bulk_market_update(stocks, cycles=10)

# Market crash
simulator.create_market_shock(stocks, shock_percent=-10.0)
```

## Usage Examples

### Example 1: Basic Trading
```python
from stock_trading_platform import StockTradingPlatform

# Initialize
platform = StockTradingPlatform()
platform.initialize_market()

# Create user
alice = platform.create_user('user_001', 'Alice', 'alice@example.com')

# Trade
platform.buy_stock(alice, 'AAPL', 10)
platform.sell_stock(alice, 'AAPL', 5)

# View portfolio
platform.display_user_portfolio(alice)
```

### Example 2: Performance Tracking
```python
# Get portfolio value over time
value1 = alice.portfolio.get_portfolio_value(platform.stocks)

# Simulate market changes
for _ in range(10):
    platform.market_simulator.market_update(platform.stocks)

# Check new value
value2 = alice.portfolio.get_portfolio_value(platform.stocks)
gain_loss = value2 - value1
```

### Example 3: Data Persistence
```python
# Save user data
platform.data_manager.save_user_portfolio(alice)
platform.data_manager.save_transactions(alice)

# Load market state
stocks = platform.data_manager.load_market_state()

# List saved users
users = platform.data_manager.list_saved_users()
```

## Common Tasks

### Task 1: Create a New User
```bash
# Via CLI
$ python interactive_cli.py
> Menu Option 2: Create New User
> Enter user ID: trader_001
> Enter name: John Smith
> Enter email: john@example.com
> Enter initial cash: 50000

# Via Python
from stock_trading_platform import StockTradingPlatform
platform = StockTradingPlatform()
user = platform.create_user('trader_001', 'John Smith', 'john@example.com', 50000)
```

### Task 2: Execute a Trade
```bash
# Via CLI
$ python interactive_cli.py
> Menu Option 3: Login
> Menu Option 6: Buy Stocks
> Enter symbol: AAPL
> Enter quantity: 10

# Via Python
platform.buy_stock(user, 'AAPL', 10)
platform.sell_stock(user, 'AAPL', 5)
```

### Task 3: Monitor Portfolio
```bash
# Via CLI
$ python interactive_cli.py
> Menu Option 5: View My Portfolio

# Via Python
platform.display_user_portfolio(user)
performance = user.portfolio.get_performance_history(platform.stocks)
```

### Task 4: Simulate Market Movement
```bash
# Via CLI
$ python interactive_cli.py
> Menu Option 9: Simulate Trading Session
> Enter number of days: 30

# Via Python
for i in range(30):
    platform.market_simulator.market_update(platform.stocks)
```

### Task 5: Trigger Market Event
```bash
# Via CLI
$ python interactive_cli.py
> Menu Option 10: Market Shock Event
> Enter shock percentage: -15

# Via Python
platform.market_simulator.create_market_shock(platform.stocks, shock_percent=-15)
```

## Understanding Fees

All trades incur a **0.1% commission fee**:

**Buy Order Example**:
```
Buy 100 shares @ $50 = $5,000
Fee (0.1%) = $5
Total Cost = $5,005
```

**Sell Order Example**:
```
Sell 100 shares @ $50 = $5,000
Fee (0.1%) = $5
Net Proceeds = $4,995
```

## Viewing Data Files

All data is saved as JSON in the `data/` directory:

```bash
# View user portfolio
type data\user_user_001.json

# View transactions
type data\transactions_user_001.json

# View market state
type data\market_state.json
```

## Debugging & Troubleshooting

### Issue: "Stock not found"
```
✗ Stock INVALID not found in market
```
**Solution**: Check available stocks via `platform.display_market_data()`

### Issue: "Insufficient funds"
```
✗ Buy failed: Insufficient funds. Available: $500.00, Required: $1005.00
```
**Solution**: Account doesn't have enough cash. Sell existing holdings or increase initial cash.

### Issue: "Insufficient shares"
```
✗ Sell failed: Insufficient shares. Holdings: 5, Attempting to sell: 10
```
**Solution**: Only own 5 shares, can't sell 10. Reduce quantity.

## Performance Metrics

Portfolio performance is tracked as:

```json
{
  "cash": 95000.00,
  "stock_value": 10000.00,
  "total_value": 105000.00,
  "total_gain_loss": 5000.00,
  "total_gain_loss_percent": 5.00,
  "timestamp": "2024-12-15T10:30:45.123456"
}
```

## Tips & Best Practices

1. **Start with the demo**: Run `stock_trading_platform.py` to understand the flow
2. **Use the interactive CLI**: Practice trading in `interactive_cli.py`
3. **Study the examples**: Run `examples.py` to see different strategies
4. **Check the code**: Each class is well-documented
5. **Save frequently**: Use menu option 11 to persist data
6. **Monitor transactions**: View full history to understand fees

## Next Steps

1. ✅ Run automated demo
2. ✅ Try interactive trading
3. ✅ Explore examples
4. ✅ Create your own trading strategy
5. ✅ Analyze performance data
6. ✅ Extend the platform with new features

## Need Help?

- Read full docs: [README.md](README.md)
- Check examples: Run `python examples.py`
- View code comments: Well-documented classes
- Browse saved data: Files in `data/` directory

---

**Happy Trading! 📈**
