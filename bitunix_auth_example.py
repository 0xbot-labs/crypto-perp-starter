"""
bitunix_auth_example.py — Reference Double SHA-256 signing helper for Bitunix Futures OpenAPI.

Docs: https://openapidoc.bitunix.com/
Full multi-exchange production bot: https://0xbot.dev/en/
"""

import hashlib
import os
import time
import uuid
import requests


BASE_URL = "https://fapi.bitunix.com"


def sign_bitunix_request(api_key: str, api_secret: str, query_params: dict | None = None, body: str = "") -> dict:
    """Build signed Bitunix OpenAPI headers using Double SHA-256."""
    nonce = uuid.uuid4().hex
    timestamp = str(int(time.time() * 1000))

    sorted_qs = ""
    if query_params:
        sorted_qs = "".join(f"{k}{query_params[k]}" for k in sorted(query_params.keys()))

    digest_input = f"{nonce}{timestamp}{api_key}{sorted_qs}{body}"
    digest = hashlib.sha256(digest_input.encode("utf-8")).hexdigest()
    signature = hashlib.sha256(f"{digest}{api_secret}".encode("utf-8")).hexdigest()

    return {
        "api-key": api_key,
        "nonce": nonce,
        "timestamp": timestamp,
        "sign": signature,
        "Content-Type": "application/json",
    }


def fetch_account_balance(api_key: str, api_secret: str, margin_coin: str = "USDT") -> dict:
    params = {"marginCoin": margin_coin}
    headers = sign_bitunix_request(api_key, api_secret, query_params=params)
    resp = requests.get(f"{BASE_URL}/api/v1/futures/account", params=params, headers=headers, timeout=10)
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    key = os.getenv("BITUNIX_API_KEY", "")
    secret = os.getenv("BITUNIX_API_SECRET", "")
    if not key or not secret:
        print("Set BITUNIX_API_KEY and BITUNIX_API_SECRET environment variables to test.")
    else:
        print(fetch_account_balance(key, secret))
