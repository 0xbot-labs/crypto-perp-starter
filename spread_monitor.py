"""
spread_monitor.py — Public perpetual orderbook spread checker using ccxt.

Flags wide-spread / thin-liquidity pairs before placing orders so bots
do not enter illiquid traps during weekend or exchange-shock sessions.
"""

import argparse
import ccxt


def check_spreads(exchange_id: str = "bingx", max_spread_pct: float = 0.50, limit: int = 15):
    cls = getattr(ccxt, exchange_id)
    ex = cls({"enableRateLimit": True, "options": {"defaultType": "swap"}})
    tickers = ex.fetch_tickers()

    usdt_swaps = [
        (sym, t)
        for sym, t in tickers.items()
        if sym.endswith("/USDT:USDT") and (t.get("quoteVolume") or 0) > 0
    ]
    usdt_swaps.sort(key=lambda x: float(x[1].get("percentage") or 0), reverse=True)

    print(f"=== Top {limit} Gainers on {exchange_id.upper()} (Max Spread: {max_spread_pct:.2f}%) ===")
    for sym, t in usdt_swaps[:limit]:
        bid = float(t.get("bid") or 0)
        ask = float(t.get("ask") or 0)
        vol = float(t.get("quoteVolume") or 0)
        chg = float(t.get("percentage") or 0)
        if bid <= 0 or ask <= 0:
            print(f"  [WARN] {sym:20s} | chg={chg:+6.1f}% | missing bid/ask")
            continue
        spread_pct = ((ask - bid) / bid) * 100.0
        status = "BLOCK (WIDE SPREAD)" if spread_pct > max_spread_pct else "OK"
        print(f"  [{status:19s}] {sym:20s} | chg={chg:+6.1f}% | spread={spread_pct:5.2f}% | vol=${vol:,.0f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Perpetual futures bid-ask spread monitor")
    parser.add_argument("--exchange", default="bingx", help="ccxt exchange id (e.g. bingx, gateio, hyperliquid)")
    parser.add_argument("--max-spread", type=float, default=0.50, help="Max allowed spread in percent")
    parser.add_argument("--limit", type=int, default=15, help="Number of top gainers to inspect")
    args = parser.parse_args()
    check_spreads(args.exchange, args.max_spread, args.limit)
