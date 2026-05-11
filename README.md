# ⚡ Upbit Listing Sniper Bot — High-Frequency Trading System

## 📖 Executive Summary
The **Upbit Listing Sniper Bot** is an institutional-grade, automated trading engine designed specifically to capitalize on the massive volatility occurring within the first seconds of new coin listing announcements on Upbit. 

By leveraging raw protocol-level connectivity (Telegram MTProto) and advanced system architecture, the engine bypasses traditional API bottlenecks. It interprets listing signals in real-time and executes Long positions on the Gate.io Futures market with sub-300 millisecond end-to-end latency. This system guarantees execution speed that consistently beats retail traders and conventional trading bots, securing optimal entry prices before market saturation.

## 🚀 Technical Architecture & Latency Optimization

Every micro-component in this system is rigorously engineered to minimize physical and network latency. The pipeline executes linearly through three highly-optimized stages:

1. **Telegram MTProto Integration (~80ms Latency):** 
   Traditional Telegram bot APIs introduce unacceptable webhook delays. This system connects directly to Telegram's core MTProto servers. It listens at the data-stream level, capturing listing announcements the absolute millisecond they are broadcasted to the channel.
2. **Deterministic Signal Parser (~5ms Latency):** 
   A lightweight, regex-optimized natural language parser that immediately extracts the asset ticker (e.g., BTC, SOL, PEPE) and verifies the listing context, rejecting false positives instantly to prevent erroneous trades.
3. **Gate.io Execution Engine (~160ms Latency):**
   - **Connection Pooling (Keep-Alive):** Maintains continuous, persistent HTTP connections to Gate.io servers to eliminate TCP/TLS handshake overhead during critical execution windows.
   - **Pre-cached Data State:** The bot runs asynchronous background threads that fetch and cache account balances (every 3s) and the master list of tradable contracts (every 60s). When a signal arrives, **zero** informational API calls are made. The bot proceeds directly to the payload execution.

## 🖼️ System Showcase & Proof of Execution

*(The following real-world screenshots demonstrate the bot's execution speed, entry precision, and resulting profitability. These are unedited logs and charts validating our high-frequency approach.)*

![Real-time System Execution Logs](./images/photo_2026-05-11%2016.51.15.jpeg)
> **Execution Logs:** The terminal output captures the millisecond-perfect response of the bot. The log proves the system's ability to intercept the MTProto signal, parse the asset ticker, calculate position sizing dynamically, and push the market order to the exchange in a fraction of a second.

![Chart Entry Precision](./images/photo_2026-05-11%2016.51.26.jpeg)
> **Surgical Market Entry:** This chart visualization illustrates the bot's precise entry point (Green marker). By executing sub-300ms, the bot secures an entry price at the very base of the breakout candle, maximizing the capture of the "listing pump" before retail volume spikes the price.

![Gate.io Order Fulfillment](./images/photo_2026-05-11%2016.51.34.jpeg)
> **Exchange Execution Validation:** Official order history from Gate.io demonstrating a successfully opened Futures position. The bot automatically applies the maximum configured leverage and fills at the optimal market price via aggressive liquidity taking.

![Profit & Loss (PnL) Result](./images/photo_2026-05-11%2016.51.37.jpeg)
> **Profitability Realized:** The final PnL capture after the bot's automated risk-management parameters triggered a safe exit. The dual-close mechanism ensured the position was liquidated profitably before the inevitable post-listing market dump.

*(Note: For a comprehensive statistical breakdown, please refer to the attached `Upbit Sniper Bot Report.pdf` located in the root directory).*

## ⚙️ Core System Features

- **Asynchronous Pre-caching:** Background threads continuously synchronize exchange data (balances, tradable pairs, tick sizes) so the main execution thread never waits on non-critical REST API responses.
- **Dynamic Capital Allocation:** Configurable capital distribution (`CAPITAL_PERCENT`). The bot automatically calculates the correct contract sizing based on your real-time available USDT balance and desired leverage.
- **Dual-Layer Risk Management (Auto-Close):** High-frequency listing pumps often reverse violently. The system implements a hard-coded time-based liquidation (e.g., auto-close after 15 seconds) using a `Reduce-Only` market order to lock in profits and protect principal capital.
- **Concurrency Locks (Trade Lock):** Built-in mutex locks prevent the system from opening multiple duplicate positions if Telegram accidentally sends duplicate messages or network stutters occur.
- **Enterprise-Grade Logging:** Structured, color-coded logging with exact millisecond timestamps allows quantitative developers to audit latency down to the network level.

## 🛠️ Deployment & Operations Guide

### 1. Environment Setup
**Prerequisites:** Python 3.8+ or higher.
```bash
# Clone the repository and navigate to the project directory
# Install required dependencies
pip install -r requirements.txt
```

### 2. Configuration (`.env`)
The system relies on strict environment variables for security.
```bash
# Generate the local environment file
cp .env.example .env
```
Edit the `.env` file with your secure credentials:
- `TELEGRAM_API_ID` & `TELEGRAM_API_HASH`: Obtain from the Telegram Developer portal (my.telegram.org).
- `GATE_API_KEY` & `GATE_API_SECRET`: Your Gate.io V4 API credentials (ensure Futures trading permissions are enabled).
- `CAPITAL_PERCENT`: The percentage of your available balance to deploy per trade (Default: `80`).
- `CLOSE_DELAY_SECONDS`: The exact time in seconds to hold the position before the auto-liquidation safety triggers (Default: `15`).
- `LEVERAGE`: Specify leverage (`0` to automatically pull max leverage, or `1-100` for fixed leverage).

### 3. Execution Modes

**Mode A: Dry-Run (Simulation)**
Highly recommended for initial setup. Tests API connectivity, MTProto signal reception, and parsing logic without deploying real capital.
```bash
python main.py --dry-run
```

**Mode B: Live Production**
Arms the system for live execution. The bot will maintain a persistent connection and deploy capital immediately upon signal reception.
```bash
python main.py
```

## ⚠️ Institutional Risk Disclaimer
This is a High-Frequency Trading (HFT) instrument that utilizes aggressive market orders and high leverage. While the system is engineered to capture micro-second inefficiencies, cryptocurrency markets are highly volatile. Slippage and liquidity gaps can occur. Users assume full responsibility for their capital allocation and trading risks. It is strictly advised to conduct extensive Dry-Run testing and deploy conservative capital limits prior to scaling.

---
*Engineered by Quantitative Developers for maximum speed, precision, and alpha generation.*
