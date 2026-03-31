# Quick Reference Guide

## 📋 File Directory

```
stock trading platform/
│
├── 🏃 RUN THESE FIRST
│   ├── stock_trading_platform.py    ← Run automated demo (2 min)
│   ├── interactive_cli.py           ← Try interactive trading
│   └── examples.py                  ← Explore 7 examples
│
├── 📖 READ THESE
│   ├── GETTING_STARTED.md          ← Quick start guide (START HERE!)
│   ├── README.md                   ← Full documentation
│   ├── ARCHITECTURE.md             ← System design
│   ├── PROJECT_SUMMARY.md          ← This project overview
│   └── requirements.txt            ← Dependencies (none!)
│
├── 🏗️ CORE CLASSES
│   ├── stock.py                    ← Stock data & prices
│   ├── user.py                     ← User accounts
│   ├── portfolio.py                ← Portfolio management
│   ├── transaction.py              ← Buy/sell tracking
│   ├── market_simulator.py         ← Market simulation
│   └── data_manager.py             ← Save/load data
│
└── 💾 DATA DIRECTORY (auto-created)
    └── data/
        ├── user_user_001.json      ← User portfolios
        ├── transactions_*.json     ← Transaction history
        ├── performance_*.json      ← Performance tracking
        └── market_state.json       ← Market snapshot
```

## 🚀 Quick Start (Pick One)

### Option 1: See It In Action (2 minutes)
```bash
python stock_trading_platform.py
```
Runs complete demo: creates users, trades stocks, simulates market, saves data.

### Option 2: Try Trading Yourself (Interactive)
```bash
python interactive_cli.py
```
Menu-driven interface for manual trading and exploration.

### Option 3: Learn By Example (Best for Learning)
```bash
python examples.py
```
Seven different usage examples showing different strategies.

## 📚 Documentation Map

| Read | For |
|------|-----|
| [GETTING_STARTED.md](GETTING_STARTED.md) | Quick tutorials & common tasks |
| [README.md](README.md) | Complete API documentation |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Design patterns & structure |
| [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) | Project overview & statistics |
| Code comments | Implementation details |

## 🏗️ Class Reference

### Stock
```python
stock = Stock("AAPL", "Apple Inc.", 150.00)
stock.update_price(155.00)
print(stock.get_change_percent())  # +3.33%
```

### Portfolio
```python
portfolio = Portfolio(cash=100000)
portfolio.buy_stock(stock, 10)
portfolio.sell_stock(stock, 5)
value = portfolio.get_portfolio_value(stocks_dict)
```

### User
```python
user = User("user_001", "Alice", "alice@example.com", 100000)
user.portfolio.buy_stock(stock, 10)
```

### MarketSimulator
```python
simulator = MarketSimulator(seed=42)
simulator.market_update(stocks)
simulator.create_market_shock(stocks, shock_percent=-10)
```

### DataManager
```python
dm = DataManager()
dm.save_user_portfolio(user)
dm.save_transactions(user)
stocks = dm.load_market_state()
```

## 🎯 Common Tasks

### Create a user programmatically
```python
from stock_trading_platform import StockTradingPlatform
platform = StockTradingPlatform()
platform.initialize_market()
user = platform.create_user('trader_001', 'John Doe', 'john@example.com')
```

### Execute a trade
```python
platform.buy_stock(user, 'AAPL', 10)
platform.sell_stock(user, 'AAPL', 5)
```

### Check portfolio status
```python
platform.display_user_portfolio(user)
performance = user.portfolio.get_performance_history(platform.stocks)
```

### Simulate market movement
```python
platform.market_simulator.market_update(platform.stocks)
```

### Save all data
```python
platform.save_all_data(user)
```

## 📊 Key Concepts

### Transaction Fees
- **Rate**: 0.1% on all trades
- **Buy**: Added to order cost
- **Sell**: Deducted from proceeds

### Market Simulation
- **Model**: Random walk with drift
- **Volatility**: 1-3% depending on stock type
- **Drift**: +0.05% per cycle (long-term growth)

### Portfolio Value
```
Total Value = Cash + Sum(Quantity × Price for each stock)
Gain/Loss = Current Value - Initial Investment
Return % = (Gain/Loss / Initial Investment) × 100
```

## 🔍 Data Files

All saved as JSON in `data/` directory:

```
user_user_001.json          → Portfolio state & holdings
transactions_user_001.json  → Complete trade history
performance_user_001.json   → Performance snapshots
market_state.json           → Current stock prices
```

## ❓ Troubleshooting

| Problem | Solution |
|---------|----------|
| Stock not found | Check available stocks with `display_market_data()` |
| Insufficient funds | Sell existing stocks or increase initial cash |
| Insufficient shares | Can't sell more than you own |
| File not found | Data directory auto-created on first save |

## 💡 Tips

1. **Start with demo**: `python stock_trading_platform.py`
2. **Check docs**: Read [GETTING_STARTED.md](GETTING_STARTED.md)
3. **Study examples**: Run `python examples.py`
4. **Explore code**: Well-commented classes
5. **Try CLI**: `python interactive_cli.py` for hands-on

## 📈 Example Output

```
MARKET DATA
==================================================
Symbol    Price      Change
AAPL      $150.50    +0.33%
GOOGL     $138.75    -1.00%
MSFT      $382.10    +0.55%

PORTFOLIO
==================================================
Portfolio Value: $100,288.19
Total Gain:      $288.19 (+0.29%)
Holdings:        4 stocks
```

## 🎓 Learn OOP Concepts

This project teaches:
- Class design and structure
- Encapsulation and data hiding
- Object composition
- State management
- Error handling
- File I/O
- Data persistence

## 🚦 Getting Help

1. **Quickest**: Run demo - `python stock_trading_platform.py`
2. **Best tutorial**: [GETTING_STARTED.md](GETTING_STARTED.md)
3. **Full docs**: [README.md](README.md)
4. **Architecture**: [ARCHITECTURE.md](ARCHITECTURE.md)
5. **Examples**: Run `python examples.py`

## 🎁 What's Included

✅ 7 core classes (OOP)
✅ Market simulation
✅ Buy/sell operations
✅ Portfolio tracking
✅ Data persistence (JSON)
✅ Interactive CLI
✅ 7 usage examples
✅ Complete documentation
✅ ~2,000 lines of code
✅ Zero external dependencies

## 🎮 Try This

1. Run: `python stock_trading_platform.py`
2. Check files: Look in `data/` directory
3. Read: [GETTING_STARTED.md](GETTING_STARTED.md)
4. Try CLI: `python interactive_cli.py`
5. Explore: `python examples.py`
6. Code: Review classes and write your own strategies

---

**Ready to trade? Start with: `python stock_trading_platform.py` 🚀**
