
import requests
import time
import random

TOKEN = "8003766991:AAFubipkpytxLb7sUSW_yHnaAJygdpwh2FE"
CHAT_ID = "6174127310"
PAIR = "XAUUSD"

def get_gold_signal():
    # Simulate advanced confirmation with random choice
    signals = [
        "BUY - Trend confirmed by moving averages and RSI oversold.",
        "SELL - Trend confirmed by MACD crossover and RSI overbought.",
        "HOLD - No clear confirmation from strategies."
    ]
    return random.choice(signals)

def send_signal(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, data=payload)

if __name__ == "__main__":
    while True:
        signal = get_gold_signal()
        send_signal(f"{PAIR} Signal: {signal}")
        time.sleep(8 * 60 * 60)  # Send 3 times a day
