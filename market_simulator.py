"""
Market simulator for generating realistic stock price movements
"""
import random
from typing import Dict
from stock import Stock


class MarketSimulator:
    """Simulates realistic market movements for stocks"""
    
    def __init__(self, seed: int = None):
        """
        Initialize market simulator
        
        Args:
            seed: Random seed for reproducibility
        """
        if seed is not None:
            random.seed(seed)
        
        self.market_cycle = 0
    
    @staticmethod
    def create_market(symbols: Dict[str, tuple]) -> Dict[str, Stock]:
        """
        Create initial market with stocks
        
        Args:
            symbols: Dict mapping symbol -> (name, initial_price)
            
        Returns:
            Dict of Stock objects
        """
        stocks = {}
        for symbol, (name, price) in symbols.items():
            stocks[symbol] = Stock(symbol, name, price)
        return stocks
    
    def simulate_price_movement(self, stock: Stock, volatility: float = 0.02):
        """
        Simulate realistic price movement
        
        Args:
            stock: Stock to update
            volatility: Volatility factor (higher = more movement)
        """
        # Random walk: 50% up/down bias + random movement
        base_change = random.uniform(-volatility, volatility)
        
        # Add slight upward drift (market moves up over time)
        drift = 0.0005
        
        # Calculate new price
        change_percent = base_change + drift
        new_price = stock.current_price * (1 + change_percent)
        
        # Ensure price stays realistic (minimum $1)
        new_price = max(1.0, new_price)
        
        stock.update_price(new_price)
    
    def market_update(self, stocks: Dict[str, Stock], 
                     volatility_factor: float = 1.0):
        """
        Update all stock prices (simulate one market cycle)
        
        Args:
            stocks: Dictionary of Stock objects
            volatility_factor: Factor to multiply default volatility by
        """
        self.market_cycle += 1
        
        for stock in stocks.values():
            # Different stocks have different volatilities
            # Tech stocks more volatile, utilities less so
            if 'TECH' in stock.name.upper() or stock.symbol in ['NVDA', 'TSLA', 'META']:
                volatility = 0.03 * volatility_factor
            elif 'UTILITY' in stock.name.upper():
                volatility = 0.01 * volatility_factor
            else:
                volatility = 0.02 * volatility_factor
            
            self.simulate_price_movement(stock, volatility)
    
    def bulk_market_update(self, stocks: Dict[str, Stock], 
                          cycles: int, volatility_factor: float = 1.0):
        """
        Perform multiple market update cycles
        
        Args:
            stocks: Dictionary of Stock objects
            cycles: Number of update cycles
            volatility_factor: Factor to multiply default volatility by
        """
        for _ in range(cycles):
            self.market_update(stocks, volatility_factor)
    
    def create_market_shock(self, stocks: Dict[str, Stock], 
                          shock_percent: float = -5.0,
                          affected_symbols: list = None):
        """
        Simulate a market shock (crash/rally)
        
        Args:
            stocks: Dictionary of Stock objects
            shock_percent: Percentage change (negative for crash)
            affected_symbols: List of symbols affected (None = all)
        """
        symbols_to_update = affected_symbols if affected_symbols else list(stocks.keys())
        
        for symbol in symbols_to_update:
            if symbol in stocks:
                stock = stocks[symbol]
                new_price = stock.current_price * (1 + shock_percent / 100)
                new_price = max(1.0, new_price)
                stock.update_price(new_price)
    
    def get_market_stats(self, stocks: Dict[str, Stock]) -> dict:
        """Get overall market statistics"""
        if not stocks:
            return {}
        
        prices = [s.current_price for s in stocks.values()]
        changes = [s.get_change_percent() for s in stocks.values()]
        
        return {
            'total_stocks': len(stocks),
            'avg_price': sum(prices) / len(prices),
            'avg_change_percent': sum(changes) / len(changes),
            'market_cycle': self.market_cycle,
            'gainers': sum(1 for c in changes if c > 0),
            'losers': sum(1 for c in changes if c < 0)
        }
