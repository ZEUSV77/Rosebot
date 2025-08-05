import requests
import time
import hashlib
import hmac
import json

class Bitget:
    def __init__(self, api_key, api_secret, passphrase):
        self.api_key = api_key
        self.api_secret = api_secret.encode()
        self.passphrase = passphrase
        self.base_url = "https://api.bitget.com"

    def _timestamp(self):
        return str(int(time.time() * 1000))

    def _sign(self, timestamp, method, request_path, body=""):
        message = f"{timestamp}{method}{request_path}{body}"
        return hmac.new(self.api_secret, message.encode(), hashlib.sha256).hexdigest()

    def _headers(self, method, path, body=""):
        timestamp = self._timestamp()
        sign = self._sign(timestamp, method, path, body)
        return {
            "ACCESS-KEY": self.api_key,
            "ACCESS-SIGN": sign,
            "ACCESS-TIMESTAMP": timestamp,
            "ACCESS-PASSPHRASE": self.passphrase,
            "Content-Type": "application/json"
        }

    def mix_account_api(self):
        return self

    def accounts(self, margin_coin):
        method = "GET"
        path = f"/api/v2/mix/account/accounts?marginCoin={margin_coin}"
        url = self.base_url + path
        headers = self._headers(method, path)
        response = requests.get(url, headers=headers)
        return response.json()
