"""
Data persistence manager for saving and loading portfolio data
"""
import json
import os
from datetime import datetime
from typing import Dict, Optional
from stock import Stock
from user import User
from portfolio import Portfolio


class DataManager:
    """Handles persistence of portfolio and market data"""
    
    def __init__(self, data_dir: str = 'data'):
        """
        Initialize data manager
        
        Args:
            data_dir: Directory to store data files
        """
        self.data_dir = data_dir
        self._ensure_data_dir()
    
    def _ensure_data_dir(self):
        """Ensure data directory exists"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    def save_user_portfolio(self, user: User) -> str:
        """
        Save user portfolio to file
        
        Args:
            user: User object to save
            
        Returns:
            File path where user data was saved
        """
        user_file = os.path.join(self.data_dir, f'user_{user.user_id}.json')
        
        with open(user_file, 'w') as f:
            json.dump(user.to_dict(), f, indent=2)
        
        return user_file
    
    def save_market_state(self, stocks: Dict[str, Stock], 
                         filename: str = 'market_state.json') -> str:
        """
        Save market state to file
        
        Args:
            stocks: Dictionary of Stock objects
            filename: Name of file to save
            
        Returns:
            File path where market data was saved
        """
        market_file = os.path.join(self.data_dir, filename)
        
        market_data = {
            'timestamp': datetime.now().isoformat(),
            'stocks': {symbol: stock.to_dict() for symbol, stock in stocks.items()}
        }
        
        with open(market_file, 'w') as f:
            json.dump(market_data, f, indent=2)
        
        return market_file
    
    def save_performance_history(self, user: User, 
                                 history: list, 
                                 filename: Optional[str] = None) -> str:
        """
        Save portfolio performance history
        
        Args:
            user: User object
            history: List of performance snapshots
            filename: Optional custom filename
            
        Returns:
            File path where data was saved
        """
        if filename is None:
            filename = f'performance_{user.user_id}.json'
        
        perf_file = os.path.join(self.data_dir, filename)
        
        data = {
            'user_id': user.user_id,
            'user_name': user.name,
            'history': history
        }
        
        with open(perf_file, 'w') as f:
            json.dump(data, f, indent=2)
        
        return perf_file
    
    def save_transactions(self, user: User, 
                         filename: Optional[str] = None) -> str:
        """
        Save transaction history
        
        Args:
            user: User object
            filename: Optional custom filename
            
        Returns:
            File path where data was saved
        """
        if filename is None:
            filename = f'transactions_{user.user_id}.json'
        
        txn_file = os.path.join(self.data_dir, filename)
        
        transactions = [t.to_dict() for t in user.portfolio.transactions]
        
        data = {
            'user_id': user.user_id,
            'timestamp': datetime.now().isoformat(),
            'transaction_count': len(transactions),
            'transactions': transactions
        }
        
        with open(txn_file, 'w') as f:
            json.dump(data, f, indent=2)
        
        return txn_file
    
    def load_market_state(self, filename: str = 'market_state.json') -> Dict[str, Stock]:
        """
        Load market state from file
        
        Args:
            filename: Name of file to load
            
        Returns:
            Dictionary of Stock objects
        """
        market_file = os.path.join(self.data_dir, filename)
        
        if not os.path.exists(market_file):
            return {}
        
        with open(market_file, 'r') as f:
            market_data = json.load(f)
        
        stocks = {}
        for symbol, stock_dict in market_data['stocks'].items():
            stock = Stock(symbol, stock_dict['name'], stock_dict['current_price'])
            stock.previous_close = stock_dict['previous_close']
            stocks[symbol] = stock
        
        return stocks
    
    def list_saved_users(self) -> list:
        """List all saved user files"""
        user_files = [f for f in os.listdir(self.data_dir) if f.startswith('user_')]
        return [f.replace('user_', '').replace('.json', '') for f in user_files]
    
    def get_file_info(self) -> dict:
        """Get information about all saved files"""
        if not os.path.exists(self.data_dir):
            return {}
        
        files = os.listdir(self.data_dir)
        info = {}
        
        for filename in files:
            filepath = os.path.join(self.data_dir, filename)
            file_size = os.path.getsize(filepath)
            mod_time = datetime.fromtimestamp(os.path.getmtime(filepath))
            
            info[filename] = {
                'size_bytes': file_size,
                'modified': mod_time.isoformat()
            }
        
        return info
