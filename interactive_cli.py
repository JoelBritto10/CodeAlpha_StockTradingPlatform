"""
Stock Trading Platform - Interactive CLI

This module provides an interactive command-line interface for the stock trading platform.
"""

from stock_trading_platform import StockTradingPlatform
from user import User
import sys


class InteractiveTradingCLI:
    """Interactive command-line interface for the trading platform"""
    
    def __init__(self):
        """Initialize the CLI"""
        self.platform = StockTradingPlatform()
        self.current_user = None
    
    def display_menu(self):
        """Display main menu"""
        print("\n" + "="*70)
        print("STOCK TRADING PLATFORM - MAIN MENU")
        print("="*70)
        if self.current_user:
            print(f"Logged in as: {self.current_user.name}")
        print("\n1.  Initialize Market")
        print("2.  Create New User")
        print("3.  Login to User Account")
        print("4.  View Market Data")
        print("5.  View My Portfolio")
        print("6.  Buy Stocks")
        print("7.  Sell Stocks")
        print("8.  View Transaction History")
        print("9.  Simulate Trading Session")
        print("10. Market Shock Event")
        print("11. Save Data to Disk")
        print("12. View Performance Summary")
        print("0.  Exit")
        print("="*70)
    
    def initialize_market(self):
        """Initialize market"""
        try:
            self.platform.initialize_market()
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def create_user(self):
        """Create new user"""
        user_id = input("Enter user ID: ").strip()
        name = input("Enter name: ").strip()
        email = input("Enter email: ").strip()
        
        try:
            cash = float(input("Enter initial cash (default 100000): ") or "100000")
            self.platform.create_user(user_id, name, email, cash)
        except ValueError as e:
            print(f"✗ Error: {e}")
    
    def login_user(self):
        """Login to user account"""
        user_id = input("Enter user ID: ").strip()
        user = self.platform.get_user(user_id)
        
        if user:
            self.current_user = user
            print(f"✓ Logged in as {user.name}")
        else:
            print(f"✗ User {user_id} not found")
    
    def buy_stocks(self):
        """Buy stocks"""
        if not self.current_user:
            print("✗ Please login first")
            return
        
        symbol = input("Enter stock symbol: ").upper().strip()
        try:
            quantity = int(input("Enter quantity: "))
            self.platform.buy_stock(self.current_user, symbol, quantity)
        except ValueError:
            print("✗ Invalid input")
    
    def sell_stocks(self):
        """Sell stocks"""
        if not self.current_user:
            print("✗ Please login first")
            return
        
        symbol = input("Enter stock symbol: ").upper().strip()
        try:
            quantity = int(input("Enter quantity: "))
            self.platform.sell_stock(self.current_user, symbol, quantity)
        except ValueError:
            print("✗ Invalid input")
    
    def market_shock(self):
        """Trigger market shock"""
        try:
            shock_percent = float(input("Enter shock percentage (e.g., -5 for 5% crash): "))
            self.platform.market_simulator.create_market_shock(
                self.platform.stocks, 
                shock_percent
            )
            print(f"✓ Market shock of {shock_percent}% triggered")
        except ValueError:
            print("✗ Invalid input")
    
    def simulate_trading(self):
        """Simulate trading session"""
        if not self.current_user:
            print("✗ Please login first")
            return
        
        try:
            days = int(input("Enter number of days to simulate (default 10): ") or "10")
            self.platform.simulate_trading_session(self.current_user, days)
        except ValueError:
            print("✗ Invalid input")
    
    def run(self):
        """Run the CLI"""
        while True:
            self.display_menu()
            choice = input("\nEnter your choice (0-12): ").strip()
            
            if choice == '0':
                print("✓ Exiting platform. Goodbye!")
                break
            elif choice == '1':
                self.initialize_market()
            elif choice == '2':
                self.create_user()
            elif choice == '3':
                self.login_user()
            elif choice == '4':
                self.platform.display_market_data()
            elif choice == '5':
                if self.current_user:
                    self.platform.display_user_portfolio(self.current_user)
                else:
                    print("✗ Please login first")
            elif choice == '6':
                self.buy_stocks()
            elif choice == '7':
                self.sell_stocks()
            elif choice == '8':
                if self.current_user:
                    self.platform.display_transactions(self.current_user)
                else:
                    print("✗ Please login first")
            elif choice == '9':
                self.simulate_trading()
            elif choice == '10':
                self.market_shock()
            elif choice == '11':
                if self.current_user:
                    self.platform.save_all_data(self.current_user)
                else:
                    print("✗ Please login first")
            elif choice == '12':
                if self.current_user:
                    self.platform.display_performance_summary(self.current_user)
                else:
                    print("✗ Please login first")
            else:
                print("✗ Invalid choice")


if __name__ == '__main__':
    cli = InteractiveTradingCLI()
    try:
        cli.run()
    except KeyboardInterrupt:
        print("\n\n✓ Platform shut down.")
        sys.exit(0)
