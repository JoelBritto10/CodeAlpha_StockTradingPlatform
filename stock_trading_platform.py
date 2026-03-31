"""
Stock Trading Platform - Main CLI Application
Simulates a basic stock trading environment with OOP design
"""

from typing import Dict, List, Optional
from stock import Stock
from user import User
from market_simulator import MarketSimulator
from data_manager import DataManager


class StockTradingPlatform:
    """Main platform class managing stocks, users, and trading"""
    
    def __init__(self):
        """Initialize the trading platform"""
        self.users: Dict[str, User] = {}
        self.stocks: Dict[str, Stock] = {}
        self.market_simulator = MarketSimulator()
        self.data_manager = DataManager()
        self.performance_history: Dict[str, list] = {}
    
    def initialize_market(self):
        """Initialize market with sample stocks"""
        initial_stocks = {
            'AAPL': ('Apple Inc.', 150.00),
            'GOOGL': ('Alphabet Inc.', 140.00),
            'MSFT': ('Microsoft Corp.', 380.00),
            'AMZN': ('Amazon.com Inc.', 170.00),
            'TSLA': ('Tesla Inc. TECH', 240.00),
            'NVDA': ('NVIDIA Corp TECH', 875.00),
            'META': ('Meta Platforms TECH', 480.00),
            'JPM': ('JPMorgan Chase', 185.00),
            'JNJ': ('Johnson & Johnson', 160.00),
            'PG': ('Procter & Gamble UTILITY', 165.00),
        }
        
        self.stocks = MarketSimulator.create_market(initial_stocks)
        print("✓ Market initialized with 10 stocks")
    
    def create_user(self, user_id: str, name: str, 
                   email: str, initial_cash: float = 100000.0) -> User:
        """
        Create a new user
        
        Args:
            user_id: Unique user identifier
            name: User's name
            email: User's email
            initial_cash: Starting cash amount
            
        Returns:
            Created User object
        """
        if user_id in self.users:
            raise ValueError(f"User {user_id} already exists")
        
        user = User(user_id, name, email, initial_cash)
        self.users[user_id] = user
        self.performance_history[user_id] = []
        
        print(f"✓ Created user: {user}")
        return user
    
    def get_user(self, user_id: str) -> Optional[User]:
        """Get user by ID"""
        return self.users.get(user_id)
    
    def display_market_data(self):
        """Display current market data"""
        print("\n" + "="*70)
        print("MARKET DATA")
        print("="*70)
        print(f"{'Symbol':<8} {'Name':<25} {'Price':>10} {'Change':>15}")
        print("-"*70)
        
        for symbol, stock in sorted(self.stocks.items()):
            change = stock.get_change_percent()
            change_str = f"+{change:.2f}%" if change >= 0 else f"{change:.2f}%"
            name = stock.name[:24]
            print(f"{symbol:<8} {name:<25} ${stock.current_price:>9.2f} {change_str:>15}")
        
        print("-"*70)
        stats = self.market_simulator.get_market_stats(self.stocks)
        print(f"Gainers: {stats['gainers']:<3} | Losers: {stats['losers']:<3} | "
              f"Avg Change: {stats['avg_change_percent']:>6.2f}%")
        print(f"Market Cycle: {stats['market_cycle']}")
    
    def display_user_portfolio(self, user: User):
        """Display user's portfolio summary"""
        print("\n" + "="*70)
        print(f"PORTFOLIO: {user.name}")
        print("="*70)
        
        # Portfolio value
        portfolio_value = user.portfolio.get_portfolio_value(self.stocks)
        gain_loss = user.portfolio.get_total_gain_loss(self.stocks)
        gain_loss_pct = user.portfolio.get_total_gain_loss_percent(self.stocks)
        
        print(f"Cash Available:        ${user.portfolio.cash:>15,.2f}")
        print(f"Stock Holdings Value:  ${portfolio_value - user.portfolio.cash:>15,.2f}")
        print(f"Total Portfolio Value: ${portfolio_value:>15,.2f}")
        print(f"Initial Investment:    ${user.portfolio.initial_cash:>15,.2f}")
        print("-"*70)
        
        if gain_loss >= 0:
            print(f"Gain/Loss:             ${gain_loss:>15,.2f} (+{gain_loss_pct:.2f}%)")
        else:
            print(f"Gain/Loss:             ${gain_loss:>15,.2f} ({gain_loss_pct:.2f}%)")
        
        # Holdings
        holdings = user.portfolio.get_holdings_summary(self.stocks)
        if holdings:
            print("\n" + "-"*70)
            print("HOLDINGS:")
            print(f"{'Symbol':<8} {'Quantity':>10} {'Price':>12} {'Value':>15}")
            print("-"*70)
            for holding in holdings:
                print(f"{holding['symbol']:<8} {holding['quantity']:>10} "
                      f"${holding['current_price']:>11.2f} ${holding['total_value']:>14,.2f}")
        else:
            print("\nNo current holdings")
        
        print("="*70)
    
    def display_transactions(self, user: User, limit: int = 10):
        """Display recent transactions"""
        transactions = user.portfolio.transactions[-limit:]
        
        if not transactions:
            print("No transactions yet")
            return
        
        print("\n" + "="*70)
        print(f"RECENT TRANSACTIONS ({len(transactions)} of {len(user.portfolio.transactions)})")
        print("="*70)
        print(f"{'ID':<10} {'Type':<6} {'Symbol':<8} {'Qty':>8} {'Price':>10} {'Total':>12} {'Time':<19}")
        print("-"*70)
        
        for txn in reversed(transactions):
            time_str = txn.timestamp.strftime('%Y-%m-%d %H:%M:%S')
            print(f"{txn.transaction_id:<10} {txn.transaction_type.value:<6} "
                  f"{txn.stock_symbol:<8} {txn.quantity:>8} ${txn.price_per_share:>9.2f} "
                  f"${txn.total_value:>11,.2f} {time_str:<19}")
        
        print("="*70)
    
    def buy_stock(self, user: User, symbol: str, quantity: int) -> bool:
        """
        Execute buy order
        
        Args:
            user: User making the purchase
            symbol: Stock symbol to buy
            quantity: Number of shares
            
        Returns:
            True if successful, False otherwise
        """
        if symbol not in self.stocks:
            print(f"✗ Stock {symbol} not found in market")
            return False
        
        stock = self.stocks[symbol]
        
        try:
            transaction = user.portfolio.buy_stock(stock, quantity)
            print(f"✓ BUY: {quantity} shares of {symbol} @ ${stock.current_price:.2f}")
            print(f"  Transaction ID: {transaction.transaction_id}")
            print(f"  Total Cost: ${transaction.total_value + transaction.get_fees():.2f}")
            return True
        except ValueError as e:
            print(f"✗ Buy failed: {e}")
            return False
    
    def sell_stock(self, user: User, symbol: str, quantity: int) -> bool:
        """
        Execute sell order
        
        Args:
            user: User making the sale
            symbol: Stock symbol to sell
            quantity: Number of shares
            
        Returns:
            True if successful, False otherwise
        """
        if symbol not in self.stocks:
            print(f"✗ Stock {symbol} not found in market")
            return False
        
        stock = self.stocks[symbol]
        
        try:
            transaction = user.portfolio.sell_stock(stock, quantity)
            print(f"✓ SELL: {quantity} shares of {symbol} @ ${stock.current_price:.2f}")
            print(f"  Transaction ID: {transaction.transaction_id}")
            print(f"  Net Proceeds: ${transaction.total_value - transaction.get_fees():.2f}")
            return True
        except ValueError as e:
            print(f"✗ Sell failed: {e}")
            return False
    
    def simulate_trading_session(self, user: User, days: int = 10):
        """
        Simulate a trading session over multiple days
        
        Args:
            user: User running the simulation
            days: Number of market cycles to simulate
        """
        print(f"\n{'='*70}")
        print(f"TRADING SIMULATION: {days} days")
        print(f"{'='*70}")
        
        for day in range(1, days + 1):
            # Update market
            self.market_simulator.market_update(self.stocks)
            
            # Occasionally trigger trades
            if day % 3 == 0:
                import random
                symbol = random.choice(list(self.stocks.keys()))
                qty = random.randint(1, 5)
                
                if random.random() > 0.5 and user.portfolio.cash > 0:
                    self.buy_stock(user, symbol, qty)
                else:
                    if symbol in user.portfolio.holdings:
                        max_qty = min(qty, user.portfolio.holdings[symbol])
                        self.sell_stock(user, symbol, max_qty)
            
            # Record performance
            perf = user.portfolio.get_performance_history(self.stocks)
            self.performance_history[user.user_id].append(perf)
            
            print(f"Day {day}: Portfolio Value: ${perf['total_value']:,.2f} "
                  f"(Change: {perf['total_gain_loss_percent']:+.2f}%)")
        
        print(f"{'='*70}")
    
    def save_all_data(self, user: User):
        """Save user data and performance history"""
        self.data_manager.save_user_portfolio(user)
        self.data_manager.save_transactions(user)
        
        if user.user_id in self.performance_history:
            self.data_manager.save_performance_history(
                user, 
                self.performance_history[user.user_id]
            )
        
        self.data_manager.save_market_state(self.stocks)
        print("✓ All data saved to disk")
    
    def display_performance_summary(self, user: User):
        """Display performance summary"""
        if user.user_id not in self.performance_history:
            return
        
        history = self.performance_history[user.user_id]
        if not history:
            print("No performance history")
            return
        
        print("\n" + "="*70)
        print("PERFORMANCE SUMMARY")
        print("="*70)
        
        # First and last snapshots
        first = history[0]
        last = history[-1]
        
        print(f"Initial Portfolio Value: ${first['total_value']:,.2f}")
        print(f"Final Portfolio Value:   ${last['total_value']:,.2f}")
        print(f"Total Return:            ${last['total_value'] - first['total_value']:,.2f}")
        print(f"Return %:                {last['total_gain_loss_percent']:+.2f}%")
        
        # Min/max values
        values = [snap['total_value'] for snap in history]
        print(f"\nLowest Value:            ${min(values):,.2f}")
        print(f"Highest Value:           ${max(values):,.2f}")
        print(f"Average Value:           ${sum(values) / len(values):,.2f}")
        print("="*70)


def main():
    """Main application entry point"""
    platform = StockTradingPlatform()
    
    print("╔" + "="*68 + "╗")
    print("║" + " STOCK TRADING PLATFORM ".center(68) + "║")
    print("║" + " Object-Oriented Trading Simulator ".center(68) + "║")
    print("╚" + "="*68 + "╝")
    
    # Initialize market
    platform.initialize_market()
    
    # Create users
    alice = platform.create_user('user_001', 'Alice Johnson', 'alice@example.com', 100000)
    bob = platform.create_user('user_002', 'Bob Smith', 'bob@example.com', 50000)
    
    # Display market
    platform.display_market_data()
    
    # Alice's trading activity
    print("\n--- Alice's Trading Activity ---")
    platform.buy_stock(alice, 'AAPL', 10)
    platform.buy_stock(alice, 'GOOGL', 5)
    platform.buy_stock(alice, 'TSLA', 3)
    platform.display_user_portfolio(alice)
    
    # Bob's trading activity
    print("\n--- Bob's Trading Activity ---")
    platform.buy_stock(bob, 'MSFT', 20)
    platform.buy_stock(bob, 'AMZN', 8)
    platform.display_user_portfolio(bob)
    
    # Simulate market movements
    print("\n--- Market Update Simulation ---")
    for _ in range(5):
        platform.market_simulator.market_update(platform.stocks)
    
    platform.display_market_data()
    
    # Show updated portfolios
    print("\n--- After Market Movement ---")
    platform.display_user_portfolio(alice)
    platform.display_user_portfolio(bob)
    
    # Run trading simulation
    platform.simulate_trading_session(alice, days=15)
    
    # Display transactions
    platform.display_transactions(alice)
    
    # Show performance summary
    platform.display_performance_summary(alice)
    
    # Sell some stocks
    print("\n--- Alice's Selling Activity ---")
    platform.sell_stock(alice, 'AAPL', 5)
    platform.display_user_portfolio(alice)
    
    # Save all data
    platform.save_all_data(alice)
    platform.save_all_data(bob)
    
    print("\n" + "="*70)
    print("Trading session complete. Check 'data/' directory for saved files.")
    print("="*70)


if __name__ == '__main__':
    main()
