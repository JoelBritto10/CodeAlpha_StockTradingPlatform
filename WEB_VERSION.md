# Stock Trading Platform - Web Version

## 🌐 Web Application Launch

Your stock trading platform now has a **full web interface**!

---

## ⚡ Quick Start

### Step 1: Install Dependencies
```bash
pip install -r requirements-web.txt
```

### Step 2: Start Web Server
```bash
python web_app.py
```

### Step 3: Open Browser
```
http://localhost:5000
```

### Step 4: Start Trading!
- Create account with any User ID
- Buy/sell stocks from market
- Monitor portfolio in real-time
- Simulate market movements

---

## 📋 Available Pages

| Page | URL | Purpose |
|------|-----|---------|
| Login | `/login` | Create account / login |
| Dashboard | `/dashboard` | Main hub, quick trading |
| Market | `/market` | View all stocks, market controls |
| Portfolio | `/portfolio` | Holdings with allocation chart |
| Transactions | `/transactions` | Complete trade history |
| Performance | `/performance` | Return metrics & stats |

---

## 🎮 Features

### Trading
✅ Buy stocks with validation
✅ Sell stocks with quantity checks  
✅ Transaction fee calculation (0.1%)
✅ Real-time cash management

### Analysis
✅ Portfolio value tracking
✅ Gain/loss calculation
✅ Asset allocation chart
✅ Holdings summary

### Market Simulation
✅ Simulate market cycles
✅ Trigger market shocks
✅ Realistic price movements
✅ View market statistics

### User Management
✅ Multiple accounts
✅ Session management
✅ Auto-save on logout
✅ Data persistence

---

## 📊 Screenshots / Pages

### Login Page
```
┌─────────────────────────────────────┐
│     Stock Trading Platform          │
│                                     │
│  User ID: [trader_001____________] │
│  Name:    [Your Name______________] │
│  Email:   [your@email.com________] │
│                                     │
│    [Login / Create Account]        │
│                                     │
│  💡 Try demo accounts:             │
│     trader_001, alice, mytrader    │
└─────────────────────────────────────┘
```

### Dashboard
```
┌────────────────────────────────────────┐
│  Portfolio Value: $100,288.98          │
│  Gain/Loss: +$288.98 (+0.29%)         │
│  Cash: $93,113.09                      │
└────────────────────────────────────────┘

┌──────────────────────┬────────────────┐
│ Quick Trade          │ Market Sim      │
│                      │                 │
│ Symbol: [AAPL____]  │ Cycles: [5]    │
│ Qty:    [10______]  │ [Simulate]     │
│ [Buy] [Sell]       │ [Shock -5%]    │
└──────────────────────┴────────────────┘

┌─────────────────────────────────────┐
│ Top Holdings                         │
│ AAPL  10  $150.00  $1,500.00        │
│ GOOGL  5  $140.00  $700.00         │
│ MSFT   8  $380.00  $3,040.00       │
└─────────────────────────────────────┘
```

### Portfolio Page
```
┌──────────────────────────────────┐
│ Holdings Summary                  │
│                      [Chart ◉]   │
│ AAPL 5 shares  $789.34           │
│ GOOGL 5 shares $702.58           │
│ JPM 3 shares   $573.77           │
│ NVDA 5 shares  $5,109.40         │
└──────────────────────────────────┘
```

### Market Page
```
┌──────────────────────────────────┐
│ All Stocks                        │
│ Symbol | Price | Change | Action │
├──────────────────────────────────┤
│ AAPL   | $150  | +0.33% | Buy Sell
│ MSFT   | $380  | -1.25% | Buy Sell
│ GOOGL  | $140  | -1.11% | Buy Sell
│ ...                              │
└──────────────────────────────────┘
```

---

## 🔄 CLI vs Web

| Feature | CLI | Web |
|---------|-----|-----|
| Display | Terminal | Browser |
| Real-time | No | Auto-refresh |
| Charts | ASCII | Interactive |
| Multi-user | Sequential | Parallel |
| Mobile | No | Yes (responsive) |
| API | Manual | REST |
| Charts | None | Yes (Chart.js) |

---

## 🛠️ API Endpoints

All endpoints require authentication (login session required).

### GET Endpoints
```
GET /api/market-data      ← All stock prices
GET /api/portfolio        ← Portfolio stats
GET /api/holdings         ← Current holdings
```

### POST Endpoints
```
POST /api/buy                 ← Buy stock
POST /api/sell                ← Sell stock
POST /api/simulate-market     ← Simulate cycles
POST /api/market-shock        ← Apply shock
```

---

## 💾 Data Files

Same as CLI version, stored in `data/` directory:

```
user_trader_001.json           → Portfolio snapshot
transactions_trader_001.json   → Trade ledger
performance_trader_001.json    → Performance history
market_state.json              → Market snapshot
```

---

## 🧪 Testing the Web App

### Create Test Account
1. Open http://localhost:5000
2. Enter User ID: `test_trader`
3. Click "Login / Create Account"

### Execute Trades
1. Go to Dashboard
2. Enter AAPL, quantity 10
3. Click Buy

### Simulate Trading
1. Go to Market  
2. Set cycles: 20
3. Click Simulate

### Check Performance
1. Go to Performance
2. View gain/loss
3. Check return percentage

---

## 🌍 Deployment Options

### Local Machine (Current)
```bash
python web_app.py
# Access: http://localhost:5000
```

### Network Access (Change Last Line)
```python
app.run(debug=True, host='0.0.0.0', port=5000)
# Access: http://<your-ip>:5000
```

### Cloud Deployment
- Heroku: Add `Procfile`
- AWS: Use Elastic Beanstalk
- Azure: Use App Service
- DigitalOcean: Use Droplet

---

## 🔐 Security Notes

- Sessions use secure cookies
- No HTTPS in debug mode (for production use HTTPS)
- Data saved to local files
- No sensitive data transmitted

---

## 📱 Browser Support

✅ Works on all modern browsers:
- Chrome/Chromium 90+
- Firefox 88+
- Safari 14+
- Edge 90+

✅ Mobile friendly:
- Responsive design
- Touch-friendly buttons
- Mobile-optimized charts

---

## ⚙️ Configuration

Edit `web_app.py` to customize:

```python
# Change port
app.run(port=8080)

# Change host
app.run(host='0.0.0.0')

# Debug mode
app.run(debug=False)  # Disable in production

# Session timeout
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(hours=24)
```

---

## 🐛 Troubleshooting

### Issue: "Address already in use"
**Solution:** Change port in `web_app.py`:
```python
app.run(port=5001)  # Use different port
```

### Issue: "Flask not found"
**Solution:** Install dependencies:
```bash
pip install -r requirements-web.txt
```

### Issue: "Templates not found"
**Solution:** Verify templates folder exists and is in same directory as `web_app.py`

### Issue: "Port 5000 refused"
**Solution:** Check if already running:
```bash
# Windows
netstat -ano | find ":5000"
taskkill /PID <PID> /F

# Mac/Linux
lsof -i :5000
kill -9 <PID>
```

---

## 📈 Performance Tips

1. **Fast Simulation**: Use smaller cycle counts (5-10)
2. **Smooth Charts**: Enable hardware acceleration in browser
3. **Auto-refresh**: Enabled every 30 seconds by default
4. **Market Updates**: Click "Update" for instant refresh

---

## 🎯 Next Steps

### For Users
1. ✅ Install Flask: `pip install -r requirements-web.txt`
2. ✅ Start server: `python web_app.py`
3. ✅ Open browser: `http://localhost:5000`
4. ✅ Create account and start trading!

### For Developers
1. Study `web_app.py` structure
2. Review template pages in `templates/`
3. Extend API endpoints
4. Add database support
5. Deploy to cloud

---

## 📚 Documentation

- **Quick Start**: This file
- **Detailed Guide**: [WEB_APP_GUIDE.md](WEB_APP_GUIDE.md)
- **CLI Version**: [README.md](README.md)
- **Architecture**: [ARCHITECTURE.md](ARCHITECTURE.md)

---

## 🎉 Ready to Go!

```bash
# 1. Install
pip install -r requirements-web.txt

# 2. Run
python web_app.py

# 3. Trade
# Open: http://localhost:5000
```

**That's it! Your web trading platform is live! 🚀**

---

## Feature Roadmap

### Completed ✅
- [x] Login/Account creation
- [x] Market display
- [x] Buy/Sell trading
- [x] Portfolio tracking
- [x] Transaction history
- [x] Performance metrics
- [x] Market simulation
- [x] Market shocks
- [x] Responsive design

### Planned 🔮
- [ ] Real-time charts
- [ ] Advanced analytics
- [ ] Portfolio alerts
- [ ] Mobile app
- [ ] Database backend
- [ ] Multi-player trading
- [ ] Leaderboards
- [ ] Risk metrics

---

## Support & Help

**Questions?**
- Read [WEB_APP_GUIDE.md](WEB_APP_GUIDE.md)  
- Check [README.md](README.md) for core concepts
- Review source code comments

**Issues?**
- Check browser console (F12)
- Verify Flask is running
- Clear browser cache

---

**Happy Web Trading! 📈💻**

*Web Version Created: March 31, 2026*  
*Platform: Stock Trading Platform v1.0 Web*
