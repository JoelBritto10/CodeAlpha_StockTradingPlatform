"""
Examples and tutorials for using the Stock Trading Platform

This module demonstrates various usage patterns and capabilities.
"""

from stock_trading_platform import StockTradingPlatform
from market_simulator import MarketSimulator
from stock import Stock


def example_1_basic_trading():
    """Example 1: Basic buy/sell operations"""
    print("\n" + "="*70)
    print("EXAMPLE 1: Basic Trading Operations")
    print("="*70)
    
    # Initialize platform
    platform = StockTradingPlatform()
    platform.initialize_market()
    
    # Create user
    user = platform.create_user('trader_001', 'John Trader', 'john@example.com')
    
    # Display initial market
    print("\nInitial market snapshot:")
    for symbol in ['AAPL', 'GOOGL', 'MSFT']:
        stock = platform.stocks[symbol]
        print(f"  {stock}")
    
    # Execute trades
    print("\n--- Executing Trades ---")
    platform.buy_stock(user, 'AAPL', 5)
    platform.buy_stock(user, 'GOOGL', 3)
    
    # Display portfolio
    platform.display_user_portfolio(user)


def example_2_market_simulation():
    """Example 2: Market price movements"""
    print("\n" + "="*70)
    print("EXAMPLE 2: Market Simulation")
    print("="*70)
    
    # Create market
    stocks = MarketSimulator.create_market({
        'AAPL': ('Apple Inc.', 150.00),
        'TSLA': ('Tesla Inc. TECH', 240.00),
    })
    
    print("\nInitial prices:")
    for symbol, stock in stocks.items():
        print(f"  {symbol}: ${stock.current_price:.2f}")
    
    # Simulate price movements
    simulator = MarketSimulator(seed=42)
    print("\nAfter 10 market updates:")
    simulator.bulk_market_update(stocks, cycles=10)
    
    for symbol, stock in stocks.items():
        print(f"  {symbol}: ${stock.current_price:.2f} ({stock.get_change_percent():+.2f}%)")


def example_3_portfolio_performance():
    """Example 3: Track portfolio performance"""
    print("\n" + "="*70)
    print("EXAMPLE 3: Portfolio Performance Tracking")
    print("="*70)
    
    platform = StockTradingPlatform()
    platform.initialize_market()
    
    # Create user with specific capital
    user = platform.create_user('investor_001', 'Mary Investor', 'mary@example.com', 50000)
    
    # Initial portfolio
    print(f"\nStarting portfolio value: ${user.portfolio.get_portfolio_value(platform.stocks):,.2f}")
    print(f"Available cash: ${user.portfolio.cash:,.2f}")
    
    # Make some investments
    platform.buy_stock(user, 'AAPL', 100)
    platform.buy_stock(user, 'MSFT', 50)
    
    print(f"\nAfter purchases:")
    print(f"Portfolio value: ${user.portfolio.get_portfolio_value(platform.stocks):,.2f}")
    print(f"Available cash: ${user.portfolio.cash:,.2f}")
    
    # Simulate market changes
    print("\nSimulating 20 market cycles...")
    simulator = MarketSimulator()
    simulator.bulk_market_update(platform.stocks, cycles=20)
    
    # Check new value
    new_value = user.portfolio.get_portfolio_value(platform.stocks)
    gain_loss = user.portfolio.get_total_gain_loss(platform.stocks)
    gain_loss_pct = user.portfolio.get_total_gain_loss_percent(platform.stocks)
    
    print(f"\nAfter market movement:")
    print(f"Portfolio value: ${new_value:,.2f}")
    print(f"Gain/Loss: ${gain_loss:,.2f} ({gain_loss_pct:+.2f}%)")


def example_4_market_crash():
    """Example 4: Market shock event"""
    print("\n" + "="*70)
    print("EXAMPLE 4: Market Shock Simulation")
    print("="*70)
    
    platform = StockTradingPlatform()
    platform.initialize_market()
    user = platform.create_user('conservative_001', 'Bob Conservative', 'bob@example.com')
    
    # Buy stocks
    platform.buy_stock(user, 'AAPL', 20)
    platform.buy_stock(user, 'MSFT', 15)
    
    value_before = user.portfolio.get_portfolio_value(platform.stocks)
    print(f"Portfolio value before crash: ${value_before:,.2f}")
    
    # Market crash
    print("\n⚠️  MARKET CRASH -10%")
    platform.market_simulator.create_market_shock(platform.stocks, shock_percent=-10.0)
    
    value_after = user.portfolio.get_portfolio_value(platform.stocks)
    loss = value_before - value_after
    
    print(f"Portfolio value after crash: ${value_after:,.2f}")
    print(f"Loss: ${loss:,.2f} ({(loss/value_before)*100:.2f}%)")


def example_5_multi_user_trading():
    """Example 5: Multiple users with different strategies"""
    print("\n" + "="*70)
    print("EXAMPLE 5: Multi-User Trading")
    print("="*70)
    
    platform = StockTradingPlatform()
    platform.initialize_market()
    
    # Create users with different strategies
    aggressive = platform.create_user('aggressive_001', 'Alice Aggressive', 'alice@example.com', 100000)
    conservative = platform.create_user('conservative_001', 'Bob Conservative', 'bob@example.com', 100000)
    
    # Aggressive strategy: tech stocks
    print("\n--- Aggressive Trader (Tech Focus) ---")
    platform.buy_stock(aggressive, 'TSLA', 20)
    platform.buy_stock(aggressive, 'NVDA', 10)
    platform.buy_stock(aggressive, 'META', 15)
    
    # Conservative strategy: blue chips
    print("\n--- Conservative Trader (Blue Chips) ---")
    platform.buy_stock(conservative, 'AAPL', 50)
    platform.buy_stock(conservative, 'JNJ', 40)
    platform.buy_stock(conservative, 'PG', 30)
    
    # Market simulation with tech rally
    print("\n--- Tech Rally Simulation ---")
    simulator = MarketSimulator()
    for i in range(10):
        simulator.market_update(platform.stocks, volatility_factor=2.0)
    
    # Compare results
    print("\nStrategy Comparison After Tech Rally:")
    print(f"Aggressive Portfolio: ${aggressive.portfolio.get_portfolio_value(platform.stocks):,.2f} "
          f"({aggressive.portfolio.get_total_gain_loss_percent(platform.stocks):+.2f}%)")
    print(f"Conservative Portfolio: ${conservative.portfolio.get_portfolio_value(platform.stocks):,.2f} "
          f"({conservative.portfolio.get_total_gain_loss_percent(platform.stocks):+.2f}%)")


def example_6_data_persistence():
    """Example 6: Save and load data"""
    print("\n" + "="*70)
    print("EXAMPLE 6: Data Persistence")
    print("="*70)
    
    platform = StockTradingPlatform()
    platform.initialize_market()
    
    user = platform.create_user('persistent_001', 'Data Trader', 'data@example.com')
    platform.buy_stock(user, 'AAPL', 10)
    platform.buy_stock(user, 'MSFT', 5)
    
    # Save data
    print("\nSaving portfolio data...")
    platform.save_all_data(user)
    
    # List saved files
    print("\nSaved files:")
    file_info = platform.data_manager.get_file_info()
    for filename, info in file_info.items():
        print(f"  {filename}")
        print(f"    Size: {info['size_bytes']} bytes")
        print(f"    Modified: {info['modified']}")


def example_7_transaction_fees():
    """Example 7: Understanding transaction fees"""
    print("\n" + "="*70)
    print("EXAMPLE 7: Transaction Fees")
    print("="*70)
    
    platform = StockTradingPlatform()
    platform.initialize_market()
    
    user = platform.create_user('fee_demo_001', 'Fee Student', 'fee@example.com', 10000)
    
    stock = platform.stocks['AAPL']
    quantity = 10
    price_per_share = stock.current_price
    
    order_value = quantity * price_per_share
    fee = order_value * 0.001  # 0.1% fee
    total_cost = order_value + fee
    
    print(f"\nBUY Order Analysis for {quantity} shares of {stock.symbol}:")
    print(f"  Price per share: ${price_per_share:.2f}")
    print(f"  Total order value: ${order_value:.2f}")
    print(f"  Transaction fee (0.1%): ${fee:.2f}")
    print(f"  Total cost: ${total_cost:.2f}")
    
    # Execute trade
    initial_cash = user.portfolio.cash
    platform.buy_stock(user, stock.symbol, quantity)
    cash_after = user.portfolio.cash
    
    print(f"\nCash before buy: ${initial_cash:.2f}")
    print(f"Cash after buy: ${cash_after:.2f}")
    print(f"Cash spent: ${initial_cash - cash_after:.2f}")
    
    # Now sell analysis
    print(f"\n--- SELL Order Analysis ---")
    sell_value = quantity * stock.current_price
    sell_fee = sell_value * 0.001
    net_proceeds = sell_value - sell_fee
    
    print(f"Total sell value: ${sell_value:.2f}")
    print(f"Transaction fee (0.1%): ${sell_fee:.2f}")
    print(f"Net proceeds: ${net_proceeds:.2f}")


def main():
    """Run all examples"""
    examples = [
        ("Basic Trading Operations", example_1_basic_trading),
        ("Market Simulation", example_2_market_simulation),
        ("Portfolio Performance", example_3_portfolio_performance),
        ("Market Crash", example_4_market_crash),
        ("Multi-User Trading", example_5_multi_user_trading),
        ("Data Persistence", example_6_data_persistence),
        ("Transaction Fees", example_7_transaction_fees),
    ]
    
    print("╔" + "="*68 + "╗")
    print("║" + " STOCK TRADING PLATFORM - EXAMPLES ".center(68) + "║")
    print("╚" + "="*68 + "╝")
    
    print("\nAvailable Examples:")
    for i, (name, _) in enumerate(examples, 1):
        print(f"  {i}. {name}")
    print(f"  0. Run All Examples")
    
    choice = input("\nSelect example (0-7): ").strip()
    
    try:
        choice = int(choice)
        if choice == 0:
            for name, example_func in examples:
                example_func()
        elif 1 <= choice <= len(examples):
            examples[choice - 1][1]()
        else:
            print("Invalid choice")
    except (ValueError, KeyboardInterrupt):
        print("Exiting examples.")


if __name__ == '__main__':
    main()
