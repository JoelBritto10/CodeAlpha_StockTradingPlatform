# Stock Trading Platform - Architecture & Design

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                  Stock Trading Platform                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  StockTradingPlatform (Main Orchestrator)                      │
│  ├── users: Dict[str, User]                                    │
│  ├── stocks: Dict[str, Stock]                                  │
│  ├── market_simulator: MarketSimulator                         │
│  ├── data_manager: DataManager                                 │
│  └── performance_history: Dict[str, list]                      │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                      Data Models                                │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Stock │ User │ Portfolio │ Transaction                         │
│                                                                 │
│  - Price tracking  - Account info    - Holdings        - Buy   │
│  - Change % calc   - Login tracking  - Cash mgmt       - Sell  │
│  - Last update     - Account link    - Transactions    - Fees  │
│                                       - Performance     - Time  │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                  Business Logic Layer                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  MarketSimulator           DataManager                          │
│  - Price movements         - Save to JSON                       │
│  - Random walk             - Load from JSON                     │
│  - Volatility              - List saved users                   │
│  - Market shock            - File operations                    │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## Class Hierarchy

### Stock
```
Stock
├── Attributes
│   ├── symbol: str
│   ├── name: str
│   ├── current_price: float
│   ├── previous_close: float
│   └── last_updated: datetime
├── Methods
│   ├── update_price(new_price)
│   ├── get_change_percent() → float
│   ├── to_dict() → dict
│   └── __repr__() → str
```

### User
```
User
├── Attributes
│   ├── user_id: str
│   ├── name: str
│   ├── email: str
│   ├── portfolio: Portfolio
│   ├── created_at: datetime
│   └── last_login: datetime
├── Methods
│   ├── update_last_login()
│   ├── get_account_info() → dict
│   ├── to_dict() → dict
│   └── __repr__() → str
```

### Portfolio
```
Portfolio
├── Attributes
│   ├── cash: float
│   ├── initial_cash: float
│   ├── holdings: Dict[str, int]
│   ├── transactions: List[Transaction]
│   └── transaction_counter: int
├── Methods
│   ├── buy_stock(stock, quantity) → Transaction
│   ├── sell_stock(stock, quantity) → Transaction
│   ├── get_holding_value(stock) → float
│   ├── get_portfolio_value(stocks) → float
│   ├── get_total_gain_loss(stocks) → float
│   ├── get_total_gain_loss_percent(stocks) → float
│   ├── get_performance_history(stocks) → dict
│   ├── get_holdings_summary(stocks) → List[dict]
│   ├── to_dict() → dict
│   └── __repr__() → str
```

### Transaction
```
Transaction
├── Attributes
│   ├── transaction_id: str
│   ├── stock_symbol: str
│   ├── transaction_type: TransactionType
│   ├── quantity: int
│   ├── price_per_share: float
│   ├── timestamp: datetime
│   └── total_value: float
├── Methods
│   ├── get_fees(fee_percent) → float
│   ├── get_net_value(fee_percent) → float
│   ├── to_dict() → dict
│   └── __repr__() → str

TransactionType (Enum)
├── BUY
└── SELL
```

### MarketSimulator
```
MarketSimulator
├── Attributes
│   ├── market_cycle: int
│   └── seed: int (for reproducibility)
├── Methods
│   ├── create_market(symbols) → Dict[str, Stock]
│   ├── simulate_price_movement(stock, volatility)
│   ├── market_update(stocks, volatility_factor)
│   ├── bulk_market_update(stocks, cycles, volatility_factor)
│   ├── create_market_shock(stocks, shock_percent, affected_symbols)
│   └── get_market_stats(stocks) → dict
```

### DataManager
```
DataManager
├── Attributes
│   └── data_dir: str
├── Methods
│   ├── save_user_portfolio(user) → str
│   ├── save_market_state(stocks, filename) → str
│   ├── save_performance_history(user, history, filename) → str
│   ├── save_transactions(user, filename) → str
│   ├── load_market_state(filename) → Dict[str, Stock]
│   ├── list_saved_users() → list
│   └── get_file_info() → dict
```

### StockTradingPlatform (Main)
```
StockTradingPlatform
├── Attributes
│   ├── users: Dict[str, User]
│   ├── stocks: Dict[str, Stock]
│   ├── market_simulator: MarketSimulator
│   ├── data_manager: DataManager
│   └── performance_history: Dict[str, list]
├── Methods (Setup)
│   └── initialize_market()
├── Methods (User Management)
│   ├── create_user(user_id, name, email, initial_cash)
│   └── get_user(user_id)
├── Methods (Display)
│   ├── display_market_data()
│   ├── display_user_portfolio(user)
│   ├── display_transactions(user, limit)
│   ├── display_performance_summary(user)
├── Methods (Trading)
│   ├── buy_stock(user, symbol, quantity)
│   └── sell_stock(user, symbol, quantity)
├── Methods (Simulation)
│   └── simulate_trading_session(user, days)
└── Methods (Persistence)
    └── save_all_data(user)
```

## Data Flow

### Buy Stock Flow
```
User.portfolio.buy_stock(stock, quantity)
  ├─ Validate quantity > 0
  ├─ Calculate total cost (including 0.1% fee)
  ├─ Check insufficient funds? → Raise ValueError
  ├─ Create Transaction object
  ├─ Update portfolio cash: cash -= total_cost
  ├─ Update holdings: holdings[symbol] += quantity
  ├─ Record transaction
  └─ Return Transaction
```

### Sell Stock Flow
```
User.portfolio.sell_stock(stock, quantity)
  ├─ Validate quantity > 0
  ├─ Check insufficient shares? → Raise ValueError
  ├─ Create Transaction object
  ├─ Calculate proceeds (minus 0.1% fee)
  ├─ Update portfolio cash: cash += net_proceeds
  ├─ Update holdings: holdings[symbol] -= quantity
  ├─ Remove symbol if holdings == 0
  ├─ Record transaction
  └─ Return Transaction
```

### Market Update Flow
```
MarketSimulator.market_update(stocks, volatility_factor)
  ├─ Increment market_cycle
  └─ For each stock:
      ├─ Determine volatility (based on stock type)
      ├─ Calculate random price movement
      ├─ Add drift factor
      ├─ Calculate new price
      ├─ Ensure price stays >= $1.00
      └─ stock.update_price(new_price)
```

### Performance Calculation Flow
```
portfolio.get_total_gain_loss(stocks)
  ├─ Calculate stock value: Σ(quantity × price for each holding)
  ├─ Total value: cash + stock value
  └─ Gain/Loss: total value - initial cash
```

## Design Patterns Used

### 1. **Object-Oriented Programming**
- Encapsulation: Each class manages its own state
- Inheritance: Not heavily used (kept simple)
- Composition: StockTradingPlatform manages multiple objects

### 2. **Singleton-like Pattern**
- One MarketSimulator per platform
- One DataManager per platform
- Centralized state management

### 3. **Repository Pattern**
- DataManager acts as repository for persistence
- Abstracts file I/O operations
- Clean separation of concerns

### 4. **Factory Pattern**
- MarketSimulator.create_market() creates Stock objects
- Platform.create_user() creates User objects

### 5. **Strategy Pattern**
- Different market volatility for different stock types
- Extensible for different market behaviors

## Transaction Fee Model

```
Fee Structure: 0.1% on all trades

BUY Order:
  order_value = quantity × price_per_share
  fee = order_value × 0.001
  total_cost = order_value + fee
  cash_deducted = total_cost

SELL Order:
  proceeds = quantity × price_per_share
  fee = proceeds × 0.001
  net_proceeds = proceeds - fee
  cash_added = net_proceeds

Fee Calculation Example:
  Buy 100 shares @ $50
  └─ Order value: $5,000
  └─ Fee: $5
  └─ Total cost: $5,005
  
  Sell 100 shares @ $50
  └─ Proceeds: $5,000
  └─ Fee: $5
  └─ Net proceeds: $4,995
```

## Market Simulation Algorithm

### Price Movement
```
change_percent = random(-volatility, +volatility) + drift

where:
  drift = 0.0005 (0.05% upward bias per cycle)
  volatility = 1%, 2%, or 3% depending on stock type
  
new_price = current_price × (1 + change_percent)
new_price = max(1.0, new_price)  # Floor at $1
```

### Volatility by Stock Type
```
Tech stocks (NVDA, TSLA, META):
  volatility = 3% per cycle
  
Regular stocks (AAPL, MSFT, JPM):
  volatility = 2% per cycle
  
Utilities (PG):
  volatility = 1% per cycle
```

## Performance Tracking

Portfolio performance is captured as snapshots:

```python
performance_snapshot = {
    'cash': current_cash,
    'stock_value': total_holdings_value,
    'total_value': cash + stock_value,
    'total_gain_loss': total_value - initial_cash,
    'total_gain_loss_percent': (gain_loss / initial_cash) × 100,
    'timestamp': datetime.now()
}
```

Multiple snapshots over time allow:
- Performance trending
- Historical analysis
- Drawdown calculation
- Return metrics

## Error Handling Strategy

```
ValueError
├─ Invalid quantity (≤ 0)
├─ Invalid price (≤ 0)
├─ Insufficient funds
├─ Insufficient shares
└─ Duplicate user ID

All errors include descriptive messages
Examples:
  "Insufficient funds. Available: $500.00, Required: $1005.00"
  "Insufficient shares. Holdings: 5, Attempting to sell: 10"
```

## Persistence Format

All data saved as **JSON** files:

```
user_*.json
└─ User account info
└─ Portfolio state (cash, holdings)
└─ All transactions

transactions_*.json
└─ Ledger of all trades
└─ Each transaction with ID, type, price, timestamp

performance_*.json
└─ Performance snapshots over time
└─ Historical value tracking

market_state.json
└─ Current prices of all stocks
└─ Previous close prices
└─ Last update time
```

## Extensibility Points

1. **New Stock Types**: Modify MarketSimulator.market_update()
2. **New Trading Rules**: Extend Portfolio class
3. **New Persistence**: Extend DataManager (database support)
4. **New Analytics**: Add new methods to Portfolio
5. **New Market Events**: Add to MarketSimulator

## Performance Characteristics

- **Time Complexity**
  - Buy/Sell: O(1)
  - Portfolio value: O(n) where n = number of holdings
  - Market update: O(m) where m = number of stocks

- **Space Complexity**
  - Portfolio: O(n) where n = holdings + transactions
  - Market: O(m) where m = number of stocks

## Testing Recommendations

1. **Unit Tests**: Test each class independently
2. **Integration Tests**: Test class interactions
3. **Simulation Tests**: Run long simulations to verify stability
4. **Data Persistence Tests**: Verify save/load cycle
5. **Edge Cases**: Test boundary conditions
   - Exact cash depletion
   - Single share holdings
   - Large portfolios
   - Rapid trading

---

**Architecture designed for clarity and extensibility while maintaining simplicity.**
