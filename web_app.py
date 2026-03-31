"""
Stock Trading Platform - Flask Web Application
Web-based interface for the stock trading platform
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from functools import wraps
import os
from datetime import datetime, timedelta

from stock_trading_platform import StockTradingPlatform

# Initialize Flask app
app = Flask(__name__)
app.secret_key = 'stock_trading_platform_secret_key'
app.config['SESSION_COOKIE_HTTPONLY'] = True

# Initialize platform
platform = StockTradingPlatform()
platform.initialize_market()

# ==================== Authentication Routes ====================

def login_required(f):
    """Decorator to require login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    """Home page - redirect to login or dashboard"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login/account selection"""
    if request.method == 'POST':
        user_id = request.form.get('user_id', '').strip()
        
        if not user_id:
            return render_template('login.html', error='User ID required')
        
        # Check if user exists, or create new
        user = platform.get_user(user_id)
        if not user:
            name = request.form.get('name', 'Trader').strip()
            email = request.form.get('email', f'{user_id}@trader.local').strip()
            try:
                user = platform.create_user(user_id, name, email, 100000)
            except ValueError as e:
                return render_template('login.html', error=str(e))
        
        session['user_id'] = user_id
        return redirect(url_for('dashboard'))
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """User logout"""
    if 'user_id' in session:
        user = platform.get_user(session['user_id'])
        if user:
            platform.save_all_data(user)
    session.pop('user_id', None)
    return redirect(url_for('login'))

# ==================== Main Routes ====================

@app.route('/dashboard')
@login_required
def dashboard():
    """Main dashboard"""
    user_id = session['user_id']
    user = platform.get_user(user_id)
    
    if not user:
        return redirect(url_for('logout'))
    
    portfolio_value = user.portfolio.get_portfolio_value(platform.stocks)
    gain_loss = user.portfolio.get_total_gain_loss(platform.stocks)
    gain_loss_pct = user.portfolio.get_total_gain_loss_percent(platform.stocks)
    
    return render_template('dashboard.html',
                         user=user,
                         portfolio_value=portfolio_value,
                         gain_loss=gain_loss,
                         gain_loss_pct=gain_loss_pct)

@app.route('/market')
@login_required
def market():
    """Market data page"""
    market_data = []
    for symbol, stock in sorted(platform.stocks.items()):
        market_data.append({
            'symbol': symbol,
            'name': stock.name,
            'price': stock.current_price,
            'change': stock.get_change_percent(),
            'change_str': f"+{stock.get_change_percent():.2f}%" if stock.get_change_percent() >= 0 else f"{stock.get_change_percent():.2f}%"
        })
    
    stats = platform.market_simulator.get_market_stats(platform.stocks)
    
    return render_template('market.html',
                         stocks=market_data,
                         stats=stats)

@app.route('/portfolio')
@login_required
def portfolio():
    """Portfolio page"""
    user_id = session['user_id']
    user = platform.get_user(user_id)
    
    portfolio_value = user.portfolio.get_portfolio_value(platform.stocks)
    gain_loss = user.portfolio.get_total_gain_loss(platform.stocks)
    gain_loss_pct = user.portfolio.get_total_gain_loss_percent(platform.stocks)
    
    holdings = user.portfolio.get_holdings_summary(platform.stocks)
    
    return render_template('portfolio.html',
                         user=user,
                         cash=user.portfolio.cash,
                         portfolio_value=portfolio_value,
                         gain_loss=gain_loss,
                         gain_loss_pct=gain_loss_pct,
                         holdings=holdings)

@app.route('/transactions')
@login_required
def transactions():
    """Transaction history page"""
    user_id = session['user_id']
    user = platform.get_user(user_id)
    
    transactions = []
    for txn in reversed(user.portfolio.transactions):
        transactions.append({
            'id': txn.transaction_id,
            'type': txn.transaction_type.value,
            'symbol': txn.stock_symbol,
            'quantity': txn.quantity,
            'price': txn.price_per_share,
            'total': txn.total_value,
            'timestamp': txn.timestamp.strftime('%Y-%m-%d %H:%M:%S')
        })
    
    return render_template('transactions.html', transactions=transactions)

@app.route('/performance')
@login_required
def performance():
    """Performance tracking page"""
    user_id = session['user_id']
    user = platform.get_user(user_id)
    
    gain_loss = user.portfolio.get_total_gain_loss(platform.stocks)
    gain_loss_pct = user.portfolio.get_total_gain_loss_percent(platform.stocks)
    portfolio_value = user.portfolio.get_portfolio_value(platform.stocks)
    
    history = platform.performance_history.get(user_id, [])
    
    return render_template('performance.html',
                         portfolio_value=portfolio_value,
                         gain_loss=gain_loss,
                         gain_loss_pct=gain_loss_pct,
                         history_count=len(history))

# ==================== API Routes ====================

@app.route('/api/market-data')
def api_market_data():
    """API: Get market data"""
    data = []
    for symbol, stock in platform.stocks.items():
        data.append({
            'symbol': symbol,
            'price': round(stock.current_price, 2),
            'change': round(stock.get_change_percent(), 2)
        })
    return jsonify(data)

@app.route('/api/portfolio')
@login_required
def api_portfolio():
    """API: Get portfolio data"""
    user_id = session['user_id']
    user = platform.get_user(user_id)
    
    portfolio_value = user.portfolio.get_portfolio_value(platform.stocks)
    gain_loss = user.portfolio.get_total_gain_loss(platform.stocks)
    
    return jsonify({
        'cash': round(user.portfolio.cash, 2),
        'stock_value': round(portfolio_value - user.portfolio.cash, 2),
        'total_value': round(portfolio_value, 2),
        'gain_loss': round(gain_loss, 2),
        'gain_loss_pct': round(user.portfolio.get_total_gain_loss_percent(platform.stocks), 2)
    })

@app.route('/api/buy', methods=['POST'])
@login_required
def api_buy():
    """API: Buy stock"""
    user_id = session['user_id']
    user = platform.get_user(user_id)
    
    data = request.get_json()
    symbol = data.get('symbol', '').upper()
    quantity = data.get('quantity', 0)
    
    try:
        quantity = int(quantity)
        if quantity <= 0:
            return jsonify({'success': False, 'error': 'Quantity must be positive'}), 400
        
        if symbol not in platform.stocks:
            return jsonify({'success': False, 'error': f'Stock {symbol} not found'}), 404
        
        stock = platform.stocks[symbol]
        transaction = user.portfolio.buy_stock(stock, quantity)
        
        return jsonify({
            'success': True,
            'message': f'Bought {quantity} shares of {symbol}',
            'transaction_id': transaction.transaction_id,
            'price': round(stock.current_price, 2),
            'total': round(transaction.total_value, 2)
        })
    except ValueError as e:
        return jsonify({'success': False, 'error': str(e)}), 400
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/sell', methods=['POST'])
@login_required
def api_sell():
    """API: Sell stock"""
    user_id = session['user_id']
    user = platform.get_user(user_id)
    
    data = request.get_json()
    symbol = data.get('symbol', '').upper()
    quantity = data.get('quantity', 0)
    
    try:
        quantity = int(quantity)
        if quantity <= 0:
            return jsonify({'success': False, 'error': 'Quantity must be positive'}), 400
        
        if symbol not in platform.stocks:
            return jsonify({'success': False, 'error': f'Stock {symbol} not found'}), 404
        
        stock = platform.stocks[symbol]
        transaction = user.portfolio.sell_stock(stock, quantity)
        
        return jsonify({
            'success': True,
            'message': f'Sold {quantity} shares of {symbol}',
            'transaction_id': transaction.transaction_id,
            'price': round(stock.current_price, 2),
            'proceeds': round(transaction.total_value, 2)
        })
    except ValueError as e:
        return jsonify({'success': False, 'error': str(e)}), 400
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/simulate-market', methods=['POST'])
@login_required
def api_simulate_market():
    """API: Simulate market movement"""
    data = request.get_json()
    cycles = data.get('cycles', 1)
    
    try:
        cycles = int(cycles)
        if cycles <= 0 or cycles > 100:
            return jsonify({'success': False, 'error': 'Cycles must be 1-100'}), 400
        
        platform.market_simulator.bulk_market_update(platform.stocks, cycles)
        
        return jsonify({
            'success': True,
            'message': f'Market updated {cycles} cycles',
            'market_cycle': platform.market_simulator.market_cycle
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/market-shock', methods=['POST'])
@login_required
def api_market_shock():
    """API: Trigger market shock"""
    data = request.get_json()
    shock_percent = data.get('shock_percent', -5)
    
    try:
        shock_percent = float(shock_percent)
        if shock_percent < -50 or shock_percent > 50:
            return jsonify({'success': False, 'error': 'Shock must be -50 to +50'}), 400
        
        platform.market_simulator.create_market_shock(platform.stocks, shock_percent)
        
        return jsonify({
            'success': True,
            'message': f'Market shock: {shock_percent}% applied'
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/holdings')
@login_required
def api_holdings():
    """API: Get holdings"""
    user_id = session['user_id']
    user = platform.get_user(user_id)
    
    holdings = []
    for symbol, qty in user.portfolio.holdings.items():
        if symbol in platform.stocks:
            stock = platform.stocks[symbol]
            holdings.append({
                'symbol': symbol,
                'quantity': qty,
                'price': round(stock.current_price, 2),
                'value': round(qty * stock.current_price, 2)
            })
    
    return jsonify(holdings)

# ==================== Error Handlers ====================

@app.errorhandler(404)
def page_not_found(e):
    """404 error handler"""
    return render_template('error.html', 
                         status_code=404,
                         message='Page not found'), 404

@app.errorhandler(500)
def server_error(e):
    """500 error handler"""
    return render_template('error.html',
                         status_code=500,
                         message='Server error'), 500

# ==================== Context Processors ====================

@app.context_processor
def inject_user():
    """Inject user info into templates"""
    if 'user_id' in session:
        user = platform.get_user(session['user_id'])
        if user:
            return {'current_user': user}
    return {'current_user': None}

# ==================== Main ====================

if __name__ == '__main__':
    print("╔" + "="*68 + "╗")
    print("║" + " STOCK TRADING PLATFORM - WEB VERSION ".center(68) + "║")
    print("╚" + "="*68 + "╝")
    print("\n🌐 Starting web application...")
    print("📍 Open browser: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop\n")
    
    app.run(debug=True, host='localhost', port=5000)
