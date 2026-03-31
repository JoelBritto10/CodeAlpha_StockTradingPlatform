"""
Portfolio class for managing user holdings and transactions
"""
from typing import Dict, List
from datetime import datetime
from transaction import Transaction, TransactionType
from stock import Stock


class Portfolio:
    """Represents a user's stock portfolio"""
    
    def __init__(self, cash: float = 100000.0):
        """
        Initialize a portfolio
        
        Args:
            cash: Initial cash amount (default $100,000)
        """
        if cash < 0:
            raise ValueError("Cash cannot be negative")
        
        self.cash = cash
        self.initial_cash = cash
        self.holdings: Dict[str, int] = {}  # symbol -> quantity
        self.transactions: List[Transaction] = []
        self.transaction_counter = 0
    
    def buy_stock(self, stock: Stock, quantity: int) -> Transaction:
        """
        Buy stocks
        
        Args:
            stock: Stock object to buy
            quantity: Number of shares to buy
            
        Returns:
            Transaction object
            
        Raises:
            ValueError: If insufficient funds or invalid quantity
        """
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        
        cost = stock.current_price * quantity
        fees = cost * 0.001  # 0.1% fee
        total_cost = cost + fees
        
        if self.cash < total_cost:
            raise ValueError(f"Insufficient funds. Available: ${self.cash:.2f}, "
                           f"Required: ${total_cost:.2f}")
        
        # Create transaction
        self.transaction_counter += 1
        transaction = Transaction(
            transaction_id=f"TXN_{self.transaction_counter:06d}",
            stock_symbol=stock.symbol,
            transaction_type=TransactionType.BUY,
            quantity=quantity,
            price_per_share=stock.current_price
        )
        
        # Update portfolio
        self.cash -= total_cost
        self.holdings[stock.symbol] = self.holdings.get(stock.symbol, 0) + quantity
        self.transactions.append(transaction)
        
        return transaction
    
    def sell_stock(self, stock: Stock, quantity: int) -> Transaction:
        """
        Sell stocks
        
        Args:
            stock: Stock object to sell
            quantity: Number of shares to sell
            
        Returns:
            Transaction object
            
        Raises:
            ValueError: If insufficient shares or invalid quantity
        """
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        
        current_holdings = self.holdings.get(stock.symbol, 0)
        if current_holdings < quantity:
            raise ValueError(f"Insufficient shares. Holdings: {current_holdings}, "
                           f"Attempting to sell: {quantity}")
        
        # Create transaction
        self.transaction_counter += 1
        transaction = Transaction(
            transaction_id=f"TXN_{self.transaction_counter:06d}",
            stock_symbol=stock.symbol,
            transaction_type=TransactionType.SELL,
            quantity=quantity,
            price_per_share=stock.current_price
        )
        
        # Update portfolio
        proceeds = stock.current_price * quantity
        fees = proceeds * 0.001  # 0.1% fee
        net_proceeds = proceeds - fees
        
        self.cash += net_proceeds
        self.holdings[stock.symbol] -= quantity
        
        if self.holdings[stock.symbol] == 0:
            del self.holdings[stock.symbol]
        
        self.transactions.append(transaction)
        
        return transaction
    
    def get_holding_value(self, stock: Stock) -> float:
        """Get the current value of holdings in a stock"""
        quantity = self.holdings.get(stock.symbol, 0)
        return quantity * stock.current_price
    
    def get_portfolio_value(self, stocks: Dict[str, Stock]) -> float:
        """Get total portfolio value (cash + holdings)"""
        stock_value = sum(
            self.get_holding_value(stocks[symbol]) 
            for symbol in self.holdings if symbol in stocks
        )
        return self.cash + stock_value
    
    def get_total_gain_loss(self, stocks: Dict[str, Stock]) -> float:
        """Calculate total gain/loss"""
        return self.get_portfolio_value(stocks) - self.initial_cash
    
    def get_total_gain_loss_percent(self, stocks: Dict[str, Stock]) -> float:
        """Calculate total gain/loss percentage"""
        if self.initial_cash == 0:
            return 0.0
        return (self.get_total_gain_loss(stocks) / self.initial_cash) * 100
    
    def get_performance_history(self, stocks: Dict[str, Stock]) -> dict:
        """Get performance metrics"""
        total_value = self.get_portfolio_value(stocks)
        gain_loss = self.get_total_gain_loss(stocks)
        gain_loss_percent = self.get_total_gain_loss_percent(stocks)
        
        return {
            'cash': self.cash,
            'stock_value': total_value - self.cash,
            'total_value': total_value,
            'total_gain_loss': gain_loss,
            'total_gain_loss_percent': gain_loss_percent,
            'timestamp': datetime.now().isoformat()
        }
    
    def get_holdings_summary(self, stocks: Dict[str, Stock]) -> List[dict]:
        """Get summary of current holdings"""
        summary = []
        for symbol, quantity in self.holdings.items():
            if symbol in stocks:
                stock = stocks[symbol]
                value = self.get_holding_value(stock)
                summary.append({
                    'symbol': symbol,
                    'quantity': quantity,
                    'current_price': stock.current_price,
                    'total_value': value
                })
        return summary
    
    def to_dict(self) -> dict:
        """Convert portfolio to dictionary"""
        return {
            'cash': self.cash,
            'initial_cash': self.initial_cash,
            'holdings': self.holdings.copy(),
            'transaction_count': len(self.transactions),
            'transactions': [t.to_dict() for t in self.transactions]
        }
    
    def __repr__(self) -> str:
        return f"Portfolio(cash=${self.cash:.2f}, holdings={len(self.holdings)} types)"
