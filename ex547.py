stocks = {"FB": 10.75, "HPQ": 37.20,"ACME": 45.23, "IBM": 205.55,"AAPL": 612.78}
n = int(input()) 
filtered = {symbol: price for symbol, price in stocks.items() if price > n}
for symbol, price in filtered.items():
    print(symbol, price)