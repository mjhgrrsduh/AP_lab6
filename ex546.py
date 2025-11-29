stocks = {"FB": 10.75, "HPQ": 37.20, "ACME": 45.23,
    "IBM": 205.55, "AAPL": 612.78}
sorted_stocks = sorted(stocks.items(), key=lambda x: x[1])
for symbol, price in sorted_stocks:
    print(f"{price} {symbol}")