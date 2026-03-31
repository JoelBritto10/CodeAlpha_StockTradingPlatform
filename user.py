"""
User class for managing trader accounts
"""
from datetime import datetime
from portfolio import Portfolio


class User:
    """Represents a trader user with account and portfolio"""
    
    def __init__(self, user_id: str, name: str, email: str, initial_cash: float = 100000.0):
        """
        Initialize a user
        
        Args:
            user_id: Unique user identifier
            name: User's name
            email: User's email
            initial_cash: Starting cash amount
        """
        self.user_id = user_id
        self.name = name
        self.email = email
        self.portfolio = Portfolio(cash=initial_cash)
        self.created_at = datetime.now()
        self.last_login = datetime.now()
    
    def update_last_login(self):
        """Update last login timestamp"""
        self.last_login = datetime.now()
    
    def get_account_info(self) -> dict:
        """Get user account information"""
        return {
            'user_id': self.user_id,
            'name': self.name,
            'email': self.email,
            'created_at': self.created_at.isoformat(),
            'last_login': self.last_login.isoformat()
        }
    
    def to_dict(self) -> dict:
        """Convert user to dictionary"""
        return {
            'user_id': self.user_id,
            'name': self.name,
            'email': self.email,
            'account_info': self.get_account_info(),
            'portfolio': self.portfolio.to_dict()
        }
    
    def __repr__(self) -> str:
        return f"User({self.name}, {self.user_id})"
