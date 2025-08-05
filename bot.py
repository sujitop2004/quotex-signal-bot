import pandas as pd
import time
import random

def get_signal():
    # Simulated EMA + RSI strategy
    ema_fast = random.uniform(1, 100)
    ema_slow = random.uniform(1, 100)
    rsi = random.uniform(0, 100)

    if ema_fast > ema_slow and rsi < 30:
        return "BUY"
    elif ema_fast < ema_slow and rsi > 70:
        return "SELL"
    else:
        return "NO TRADE"

while True:
    signal = get_signal()
    print(f"[{time.strftime('%H:%M:%S')}] Signal: {signal}")
    time.sleep(10)  # check every 10 seconds
