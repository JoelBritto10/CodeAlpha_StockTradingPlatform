"""
Stock class and market-related data structures
"""
from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class Stock:
    """Represents a stock with symbol, name, and price information"""
    
    symbol: str
    name: str
    current_price: float
    previous_close: float
    last_updated: datetime
    
    def __init__(self, symbol: str, name: str, initial_price: float):
        """Initialize a stock"""
        self.symbol = symbol
        self.name = name
        self.current_price = initial_price
        self.previous_close = initial_price
        self.last_updated = datetime.now()
    
    def update_price(self, new_price: float):
        """Update the stock price"""
        if new_price <= 0:
            raise ValueError("Stock price must be positive")
        self.previous_close = self.current_price
        self.current_price = new_price
        self.last_updated = datetime.now()
    
    def get_change_percent(self) -> float:
        """Calculate percentage change from previous close"""
        if self.previous_close == 0:
            return 0.0
        return ((self.current_price - self.previous_close) / self.previous_close) * 100
    
    def to_dict(self) -> dict:
        """Convert stock to dictionary"""
        return {
            'symbol': self.symbol,
            'name': self.name,
            'current_price': self.current_price,
            'previous_close': self.previous_close,
            'change_percent': self.get_change_percent(),
            'last_updated': self.last_updated.isoformat()
        }
    
    def __repr__(self) -> str:
        change = self.get_change_percent()
        change_str = f"+{change:.2f}%" if change >= 0 else f"{change:.2f}%"
        return f"{self.symbol} ({self.name}): ${self.current_price:.2f} {change_str}"
