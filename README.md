# Crypto Perpetual Bot Starter (Python) — Multi-Exchange & Orderbook Spread Guard

Lightweight, open-source Python starter utilities for **perpetual futures** traders and bot engineers working across **BingX, Bitunix, Gate.io, XT.com, Hyperliquid, and Aster DEX**.

Built by **[0xBot](https://0xbot.dev/en/)** — the systematic multi-exchange short trading engine.

---

## Included Free Utilities (Public Endpoints Only)

1. **`spread_monitor.py`** — Fetches live perpetual markets via `ccxt` and flags illiquid / wide-spread pairs (`bid/ask spread > 0.50%`) so your bot avoids thin-book slippage traps.
2. **`bitunix_auth_example.py`** — Clean reference implementation for Bitunix Futures OpenAPI (`https://fapi.bitunix.com`) Double SHA-256 request signing.

## Quick Start

```bash
git clone https://github.com/0xbot-labs/crypto-perp-starter.git
cd crypto-perp-starter
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt

# Check live bid-ask spreads on BingX or Gate.io
python3 spread_monitor.py --exchange bingx --limit 15
```

---

## Engineering Guides & Live Production Architecture

- **[Orderbook Depth Guard (409-Trade Empirical Study)](https://0xbot.dev/guides/orderbook-depth-guard/)** — Why thin orderbooks silently destroy win rate and Profit Factor.
- **[Avoiding Short Squeezes with Funding Rate Filters](https://0xbot.dev/guides/funding-rate-squeeze-filter/)** — How to filter out crowded negative-FR traps and lock profits with trailing stops.
- **[Multi-Exchange CEX & DEX Bot Architecture](https://0xbot.dev/guides/multi-exchange-cex-dex-architecture/)** — Isolating venue-level liquidity shocks across 6+ live exchanges.

---

## Looking for the Full Production 0xBot Source Code?

This repository provides **connection & spread-check building blocks only** (no proprietary entry signals or execution strategies).

- **Full Un-Obfuscated Source Code (English)**: [https://0xbot.dev/en/](https://0xbot.dev/en/)
- **日本語版公式サイト**: [https://0xbot.dev/](https://0xbot.dev/)
- **Live Verified BingX Track Record (Global #101)**: [BingX Copy Trading Profile](https://bingx.com/ja/CopyTrading/1438585805992665094?apiIdentity=1652863940413542463&accountEnum=BINGX_SWAP_FUTURES)
- **X (Twitter)**: [@0xbot_jp](https://x.com/0xbot_jp)

*Disclaimer: Software engineering and educational utilities only. Not financial advice.*
