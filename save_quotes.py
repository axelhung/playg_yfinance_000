import yfinance as yf
# from datetime import datetime, timezone

yf.set_tz_cache_location("/tmp/py-yfinance")
file_key = f"latest_quotes.csv"

# by enabling this section u need to import datetime ( install library datetime )
# # 0. Generate a unique filename with a UTC timestamp
# # Generates e.g. "2026-12-02T05-19-00Z" (UTC, zero spaces, OS-safe)
# timestamp = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H-%M-%SZ')
# file_key = f"output_{timestamp}.csv"

# 1. Assign an array (list) of tickers (US & Hong Kong examples)
# alternatively u can input this list array of codes otherwise
tickers =    \
	["0P0001DWHR.HK" \
	, "0P0001DWHR.HK" \
	, "0P0000XZZE.HK" \
	, "0P0001N0XG.HK" \
	, "0P0001RSU9.HK" \
	, "0P000019TO" \
	, "0P0001SQD8.HK" \
	, "0P0000X6L1.NZ" \
	, "0P0001QUQA.HK" \
	, "0P00037FG2.SW" \
	, "0P0001IZOB.HK" \
	]

# # Fetch the last 5 days of historical market data
# obj_ticker = yf.Ticker("NVDA")
# history = obj_ticker.history(period="5d")
# 2. Download the last 5 days (handles weekends/holidays safely)
data = yf.download(tickers, period="5d")

# 3. Extract the 'Close' prices and take the very last row (.iloc[-1])
last_quotes = data["Close"].iloc[-1]

# 4. Format into a clean table and save to CSV
df = last_quotes.reset_index()
df.columns = ["Ticker", "Last_Price"]
df.to_csv(file_key , index=False)

print(f"data written to file {file_key}")

print(df)
