import ccxt
import pandas as pd

exchange = ccxt.binance()

data = exchange.fetch_ohlcv(
    'BTC/USDT',
    timeframe='1w',
    limit=100
)

df = pd.DataFrame(
    data,
    columns=['timestamp', 'open', 'high', 'low', 'close', 'volume']
)

df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')

ohlc = df[['timestamp', 'open', 'high', 'low', 'close']]

print(ohlc)

ohlc.to_csv('btc_weekly_100.csv', index=False)

print("\nفایل btc_weekly_100.csv ذخیره شد.")
