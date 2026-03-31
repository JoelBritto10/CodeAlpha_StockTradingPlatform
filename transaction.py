"""
Transaction class for recording buy/sell operations
"""
from enum import Enum
from datetime import datetime
from typing import Optional


class TransactionType(Enum):
    """Types of transactions"""
    BUY = "BUY"
    SELL = "SELL"


class Transaction:
    """Represents a buy/sell transaction"""
    
    def __init__(self, transaction_id: str, stock_symbol: str, 
                 transaction_type: TransactionType, quantity: int, 
                 price_per_share: float, timestamp: Optional[datetime] = None):
        """
        Initialize a transaction
        
        Args:
            transaction_id: Unique identifier for the transaction
            stock_symbol: Symbol of the stock being traded
            transaction_type: BUY or SELL
            quantity: Number of shares traded
            price_per_share: Price per share at the time of transaction
            timestamp: Time of transaction (defaults to now)
        """
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        if price_per_share <= 0:
            raise ValueError("Price must be positive")
        
        self.transaction_id = transaction_id
        self.stock_symbol = stock_symbol
        self.transaction_type = transaction_type
        self.quantity = quantity
        self.price_per_share = price_per_share
        self.timestamp = timestamp or datetime.now()
        self.total_value = quantity * price_per_share
    
    def get_fees(self, fee_percent: float = 0.1) -> float:
        """Calculate transaction fees (default 0.1%)"""
        return self.total_value * (fee_percent / 100)
    
    def get_net_value(self, fee_percent: float = 0.1) -> float:
        """Get net value after fees"""
        if self.transaction_type == TransactionType.BUY:
            return self.total_value + self.get_fees(fee_percent)
        else:  # SELL
            return self.total_value - self.get_fees(fee_percent)
    
    def to_dict(self) -> dict:
        """Convert transaction to dictionary"""
        return {
            'transaction_id': self.transaction_id,
            'stock_symbol': self.stock_symbol,
            'type': self.transaction_type.value,
            'quantity': self.quantity,
            'price_per_share': self.price_per_share,
            'total_value': self.total_value,
            'timestamp': self.timestamp.isoformat()
        }
    
    def __repr__(self) -> str:
        return (f"Transaction({self.transaction_type.value}: {self.quantity} shares of "
                f"{self.stock_symbol} @ ${self.price_per_share:.2f})")
