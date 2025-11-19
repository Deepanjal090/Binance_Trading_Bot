import time
import hmac
import hashlib
import requests
from dotenv import load_dotenv
import os
from src.logger import setup_logger

load_dotenv()
logger = setup_logger()

class BasicBot:
    def __init__(self):
        self.api_key = os.getenv("API_KEY")
        self.api_secret = os.getenv("API_SECRET")
        self.base_url = os.getenv("TESTNET_URL")

        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": self.api_key})

        logger.info("Trading Bot initialized (Futures Testnet)")

    def _sign(self, params):
        query = "&".join([f"{k}={params[k]}" for k in params])
        signature = hmac.new(
            self.api_secret.encode(),
            query.encode(),
            hashlib.sha256
        ).hexdigest()

        params["signature"] = signature
        return params

    def place_market_order(self, symbol, side, quantity):
        logger.info(f"Placing MARKET {side} {symbol} {quantity}")

        params = {
            "symbol": symbol,
            "side": side,
            "type": "MARKET",
            "quantity": quantity,
            "timestamp": int(time.time() * 1000)
        }

        signed_params = self._sign(params)
        url = f"{self.base_url}/fapi/v1/order"
        r = self.session.post(url, params=signed_params)

        logger.info(f"Response: {r.text}")
        return r.json()

    def place_limit_order(self, symbol, side, quantity, price):
        logger.info(f"Placing LIMIT {side} {symbol} qty={quantity} price={price}")

        params = {
            "symbol": symbol,
            "side": side,
            "type": "LIMIT",
            "timeInForce": "GTC",
            "price": price,
            "quantity": quantity,
            "timestamp": int(time.time() * 1000)
        }

        signed_params = self._sign(params)
        url = f"{self.base_url}/fapi/v1/order"
        r = self.session.post(url, params=signed_params)

        logger.info(f"Response: {r.text}")
        return r.json()

    def place_stop_limit_order(self, symbol, side, quantity, stop_price, limit_price):
        logger.info(f"Placing STOP-LIMIT {side} {symbol} qty={quantity} stop={stop_price} limit={limit_price}")

        params = {
            "symbol": symbol,
            "side": side,
            "type": "STOP",
            "quantity": quantity,
            "stopPrice": stop_price,
            "price": limit_price,
            "timeInForce": "GTC",
            "timestamp": int(time.time() * 1000)
        }

        signed_params = self._sign(params)
        url = f"{self.base_url}/fapi/v1/order"
        r = self.session.post(url, params=signed_params)

        logger.info(f"Response: {r.text}")
        return r.json()

    def place_twap_order(self, symbol, side, total_quantity, slices=5, interval=5):
        logger.info(
            f"Starting TWAP: {side} {symbol} total={total_quantity} slices={slices} interval={interval}s"
        )

        slice_qty = total_quantity / slices
        results = []

        for i in range(slices):
            try:
                logger.info(f"TWAP Slice {i+1}/{slices}: {slice_qty}")
                resp = self.place_market_order(symbol, side, round(slice_qty, 8))
                results.append(resp)
            except Exception as e:
                logger.error(f"TWAP slice {i+1} failed: {e}")
                results.append({"error": str(e)})

            if i < slices - 1:
                time.sleep(interval)

        return results
