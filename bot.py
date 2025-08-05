import time
import hmac
import hashlib
import base64
import requests
import json
import datetime
from dotenv import load_dotenv
import os

# === Load environment variables ===
load_dotenv()

API_KEY = os.getenv("API_KEY")
SECRET_KEY = os.getenv("API_SECRET")
PASSPHRASE = os.getenv("API_PASSPHRASE")

# ✅ Hardcoded BASE_URL (not using .env to avoid parsing issues)
BASE_URL = "https://api.bitget.com"

HEADERS_BASE = {
    "Content-Type": "application/json",
    "ACCESS-KEY": API_KEY,
    "ACCESS-PASSPHRASE": PASSPHRASE
}

PRODUCT_TYPE = "USDT-FUTURES"

SYMBOLS = {
    "BTCUSDT": "BTCUSDT_UMCBL",
    "XRPUSDT": "XRPUSDT_UMCBL",
    "PAXGUSDT": "PAXGUSDT_UMCBL",
    "LINKUSDT": "LINKUSDT_UMCBL",
    "SOLUSDT": "SOLUSDT_UMCBL"
}

weekend_lock = ["BTCUSDT", "XRPUSDT"]

def generate_signature(timestamp, method, request_path, query_string='', body=''):
    prehash_string = f"{timestamp}{method.upper()}{request_path}"
    if query_string:
        prehash_string += f"?{query_string}"
    prehash_string += body
    signature = hmac.new(
        SECRET_KEY.encode('utf-8'),
        prehash_string.encode('utf-8'),
        hashlib.sha256
    ).digest()
    return base64.b64encode(signature).decode()

def get_account_info():
    request_path = "/api/v2/mix/account/accounts"
    query_string = f"productType={PRODUCT_TYPE}"
    timestamp = str(int(time.time() * 1000))
    method = "GET"
    sign = generate_signature(timestamp, method, request_path, query_string)

    headers = HEADERS_BASE.copy()
    headers.update({
        "ACCESS-SIGN": sign,
        "ACCESS-TIMESTAMP": timestamp
    })

    url = f"{BASE_URL}{request_path}?{query_string}"
    response = requests.get(url, headers=headers)
    return response.json()

def scan_for_setup(symbol):
    print(f"[{symbol}] Scanning for setup...")

def main():
    print("=== Bot Startup ===")
    try:
        info = get_account_info()
        print("Account Info:", info)
    except Exception as e:
        print("Error fetching account info:", str(e))

    today = datetime.datetime.utcnow().weekday()
    for symbol in SYMBOLS:
        if symbol in weekend_lock and today >= 5:
            continue
        scan_for_setup(symbol)
    print("=== Bot check complete ===")

if name == "main":
    main()