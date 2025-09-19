# 🤖 AI PPO Trading System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/ba#### 🔄 **Continuous Training** ```
ai-ppo/
├── 🌐 gui/                    # Web application dashboard
│   ├── app.py                 # Main Streamlit app
│   └── run_gui.py            # Application launcher
├── 📊 src/                    # Core trading system
│   ├── agents/               # PPO agent implementation
│   ├── data/                 # Data collection & processing
│   ├── environments/         # Trading environment
│   ├── evaluation/           # Backtesting & metrics
│   └── utils/               # Utilities & configuration
├── 📈 models/                # Trained AI models
├── ⚙️ config/                # Configuration files
├── 📝 logs/                  # Training and system logs
├── 🛡️ system_backups/        # System restore points
├── 🚨 emergency_reset.py     # Quick system recovery
├── 🔧 system_restore.py      # Advanced backup/restore
├── 🚀 train_enhanced.py      # Advanced training script
├── 📋 requirements.txt       # Python dependencies
└── 📖 README.md             # This file
```ain_enhanced.py --mode continuous --timesteps 50000
```

#### 📊 **Run Backtesting**
```bash
python src/backtest.py --config config/config.yaml --model models/best_model.pt
```

#### 🔍 **System Health Check**
```bash
python system_restore.py validate
```T-green)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![Status](https://img.shields.io/badge/Status-Active%20Development-orange)

**A sophisticated Proximal Policy Optimization (PPO) reinforcement learning system for automated stock trading**

[🚀 Quick Start](#-quick-start) • [📊 Features](#-features) • [🛠️ Installation](#️-installation) • [📖 Documentation](#-documentation) • [⚠️ Disclaimer](#️-disclaimer)

</div>

---

## 🎯 What is AI PPO Trading System?

The AI PPO Trading System is an advanced **reinforcement learning** platform that uses **Proximal Policy Optimization (PPO)** to learn optimal trading strategies. The system trains AI agents to make buy/sell decisions by analyzing market data, technical indicators, and price patterns.

### 🧠 How It Works

1. **Data Collection**: Gathers real-time and historical market data from multiple sources
2. **Feature Engineering**: Calculates 20+ technical indicators (RSI, MACD, Bollinger Bands, etc.)
3. **RL Training**: Uses PPO algorithm to train an agent that learns trading patterns
4. **Backtesting**: Tests strategies on historical data with comprehensive metrics
5. **Live Trading**: Deploys trained models for real-time trading (paper trading supported)

---

## 📊 Features

### 🎛️ **Web-Based Dashboard**
- 📈 **Real-time Portfolio Monitoring** - Track performance, positions, and P&L
- ⚙️ **Configuration Management** - Easy setup of trading parameters
- 🎯 **Model Training Interface** - Train AI models with live progress tracking
- 📊 **Advanced Backtesting** - Test strategies with detailed performance metrics
- 📡 **Live Trading** - Deploy models with risk management controls

### 🤖 **Reinforcement Learning**
- **PPO Algorithm** - State-of-the-art policy optimization
- **Custom Trading Environment** - Gym-compatible environment for stock trading
- **Continuous Learning** - Models that adapt to changing market conditions
- **Multi-timeframe Support** - Train on different time horizons

### 📈 **Data & Analysis**
- **Multiple Data Sources** - Yahoo Finance, Alpha Vantage, Alpaca Markets
- **20+ Technical Indicators** - SMA, EMA, RSI, MACD, Bollinger Bands, and more
- **Real-time WebSocket Streams** - Live market data integration
- **Advanced Charting** - Interactive price charts and analysis tools

### 🛡️ **Risk Management**
- **Position Sizing** - Intelligent position management
- **Stop-Loss & Take-Profit** - Automated risk controls
- **Paper Trading Mode** - Test strategies without real money
- **Comprehensive Metrics** - Sharpe ratio, max drawdown, win rate, etc.

---

## 🆕 Latest Updates (September 2025)

### ✨ **Production-Ready Release**
- **🔥 Real Data Integration** - No more sample data! Now uses live market data from YFinance and Alpaca
- **🚀 Auto-Credential Detection** - GUI automatically detects API keys from .env file
- **📡 WebSocket Streaming** - Real-time market data via Alpaca WebSocket API
- **🛡️ Golden State Backup** - Advanced system recovery and backup functionality
- **🧹 Clean Production Build** - Removed all test files and debug code for clean deployment

### 🔧 **Technical Improvements**
- **Multi-Provider Support** - YFinance (free) and Alpaca Markets (professional)
- **Enhanced Error Handling** - Robust fallback mechanisms and user-friendly error messages
- **Streamlined Installation** - One-command setup and launch
- **Emergency Recovery** - `python emergency_reset.py --reset` for quick system restoration

---

## 🚀 Quick Start

### ⚡ **One-Command Launch**

```bash
# Clone the repository
git clone https://github.com/MasstarVT/ai-ppo.git
cd ai-ppo

# Install dependencies
pip install -r requirements.txt

# Start the web application
cd gui
python run_gui.py
```

🌐 **Open your browser to:** `http://localhost:8501`

### 🎯 **What You'll Get**
- ✅ **Working GUI** with professional interface
- ✅ **Real Market Data** from YFinance (no API keys needed)
- ✅ **Alpaca Integration** ready (just add your API keys to .env)
- ✅ **Live Data Analysis** with actual stock prices
- ✅ **Emergency Recovery** system for peace of mind

That's it! Your AI trading dashboard is now running! 🎉

---

## 🛠️ Installation

### 📋 **Prerequisites**
- Python 3.8 or higher
- 4GB+ RAM recommended
- Internet connection for market data

### 🔧 **Step-by-Step Installation**

1. **Clone the Repository**
   ```bash
   git clone https://github.com/MasstarVT/ai-ppo.git
   cd ai-ppo
   ```

2. **Install Python Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set Up API Keys** (Optional)
   Create a `.env` file in the root directory:
   ```env
   # Alpaca Markets (for live data)
   ALPACA_API_KEY=your_alpaca_key_here
   ALPACA_SECRET_KEY=your_alpaca_secret_here
   
   # Alpha Vantage (alternative data source)
   ALPHA_VANTAGE_API_KEY=your_alpha_vantage_key_here
   ```

4. **Verify Installation**
   ```bash
   python setup.py
   ```

5. **Launch the Application**
   ```bash
   cd gui
   python run_gui.py
   ```

---

## 🎮 Usage Guide

### 🌐 **Web Interface (Recommended)**

The web dashboard provides everything you need:

1. **📊 Dashboard** - Portfolio overview and performance metrics
2. **⚙️ Configuration** - Set trading parameters and AI hyperparameters  
3. **📈 Data Analysis** - Analyze market data and technical indicators
4. **🎯 Training** - Train AI models with real-time progress
5. **📊 Backtesting** - Test strategies on historical data
6. **📡 Live Trading** - Deploy models for real-time trading
7. **📁 Model Management** - Manage and compare trained models

### 💻 **Command Line Interface**

For advanced users, you can also use the CLI:

#### 🎯 **Train a New Model**
```bash
python train_enhanced.py --mode new --timesteps 100000 --config config/config.yaml
```

#### 🔄 **Continue Training**
```bash
python train_enhanced.py --mode continue --model models/my_model.pt --timesteps 50000
```

#### 📊 **Run Backtesting**
```bash
python src/backtest.py --config config/config.yaml --model models/best_model.pt
```

#### 📡 **Test Real-time Data**
```bash
python test_realtime_stream.py
```

---

## 📂 Project Structure

```
ai-ppo/
├── 🌐 gui/                    # Web application dashboard
│   ├── app.py                 # Main Streamlit app
│   └── run_gui.py            # Application launcher
├── 📊 src/                    # Core trading system
│   ├── agents/               # PPO agent implementation
│   ├── data/                 # Data collection & processing
│   ├── environments/         # Trading environment
│   ├── evaluation/           # Backtesting & metrics
│   └── utils/               # Utilities & configuration
├── 📈 models/                # Trained AI models
├── ⚙️ config/                # Configuration files
├── � logs/                  # Training and system logs
├── 🧪 test_alpaca.py         # API connection test
├── 🧪 test_realtime_stream.py # WebSocket streaming test
├── 🚀 train_enhanced.py      # Advanced training script
├── �📋 requirements.txt       # Python dependencies
└── 📖 README.md             # This file
```

---

## 🔧 Configuration

### 📝 **Main Configuration File**
Edit `config/config.yaml` to customize:

```yaml
trading:
  symbols: ["AAPL", "MSFT", "GOOGL"]  # Stocks to trade
  timeframe: "1m"                      # Data timeframe
  initial_balance: 100000              # Starting capital

ppo:
  learning_rate: 0.0003               # AI learning rate
  batch_size: 64                      # Training batch size
  timesteps: 100000                   # Training duration

risk_management:
  max_position_size: 0.1              # Max 10% per position
  stop_loss: 0.02                     # 2% stop loss
  take_profit: 0.04                   # 4% take profit
```

### 🔑 **API Configuration**
Set up your API keys in `.env` file for live data:

| Provider | Purpose | Free Tier |
|----------|---------|-----------|
| **Alpaca Markets** | Live trading & real-time data | ✅ Yes |
| **Alpha Vantage** | Alternative data source | ✅ Limited |
| **Yahoo Finance** | Historical data (default) | ✅ Yes |

---

## 📊 Performance Metrics

The system tracks comprehensive performance metrics:

| Metric | Description |
|--------|-------------|
| **Total Return** | Overall portfolio performance |
| **Sharpe Ratio** | Risk-adjusted returns |
| **Max Drawdown** | Largest peak-to-trough decline |
| **Win Rate** | Percentage of profitable trades |
| **Profit Factor** | Ratio of gross profit to gross loss |
| **Calmar Ratio** | Return vs max drawdown |

---

## 🔬 Advanced Features

### 🧠 **Machine Learning**
- **PPO Algorithm**: Advanced reinforcement learning
- **Custom Reward Functions**: Tailored for trading
- **Multi-Agent Support**: Train multiple strategies
- **Transfer Learning**: Adapt models to new markets

### 📈 **Technical Analysis**
- **20+ Indicators**: RSI, MACD, Bollinger Bands, Stochastic, etc.
- **Pattern Recognition**: Candlestick patterns and chart formations
- **Volume Analysis**: Volume-price relationships
- **Market Regime Detection**: Bull/bear market identification

### 🌐 **Real-time Features**
- **WebSocket Streaming**: Live market data
- **Real-time Predictions**: AI decisions in real-time
- **Dynamic Rebalancing**: Portfolio adjustments
- **Alert System**: Trading signals and notifications

---

## 🚨 System Recovery & Maintenance

### 🛡️ **Golden State Backup System**
This system includes an advanced backup and recovery system to protect against any issues:

```bash
# Quick emergency reset (if something breaks)
python emergency_reset.py --reset

# Check system health
python system_restore.py validate

# Create a backup before making changes
python system_restore.py snapshot --name "before_my_changes"

# List all available backups
python system_restore.py list
```

### 🔧 **System Validation**
Verify everything is working correctly:
```bash
# Comprehensive system health check
python system_restore.py validate

# Quick reference for all commands
python QUICK_REFERENCE.py
```

### 🐛 **Debug Mode**
Enable detailed logging:
```bash
export AI_PPO_DEBUG=true
python gui/run_gui.py
```

---

## 🤝 Contributing

We welcome contributions! Here's how to get started:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Commit your changes**: `git commit -m 'Add amazing feature'`
4. **Push to the branch**: `git push origin feature/amazing-feature`
5. **Open a Pull Request**

### 🐛 **Bug Reports**
Please include:
- Python version
- Operating system
- Error messages
- Steps to reproduce

---

## 📚 Documentation

- 📖 **[User Guide](docs/user-guide.md)** - Detailed usage instructions
- 🤖 **[AI Training Guide](docs/training.md)** - How to train models
- 📊 **[Backtesting Guide](docs/backtesting.md)** - Strategy testing
- 🔧 **[API Reference](docs/api.md)** - Technical documentation

---

## ⚠️ Disclaimer

> **⚠️ IMPORTANT**: This software is for **educational and research purposes only**.
> 
> - **Not Financial Advice**: This is not investment advice
> - **Use at Your Own Risk**: Trading involves substantial risk of loss
> - **Paper Trading First**: Always test with paper trading before using real money
> - **No Guarantees**: Past performance does not guarantee future results
> 
> The authors are not responsible for any financial losses incurred from using this software.

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **OpenAI Gym** - Reinforcement learning environment framework
- **Stable Baselines3** - PPO algorithm implementation  
- **Streamlit** - Web application framework
- **Alpaca Markets** - Trading API and market data
- **Yahoo Finance** - Historical market data

---

<div align="center">

**⭐ Star this repository if you find it helpful!**

[🐛 Report Bug](https://github.com/MasstarVT/ai-ppo/issues) • [💡 Request Feature](https://github.com/MasstarVT/ai-ppo/issues) • [💬 Discussions](https://github.com/MasstarVT/ai-ppo/discussions)

</div>