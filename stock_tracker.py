stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 2800,
    "MSFT": 320
}

portfolio = {}
total = 0

print("Stock Portfolio Tracker")

while True:
    stock = input("Enter stock name (or 'done'): ").upper()

    if stock == "DONE":
        break

    if stock not in stocks:
        print("Stock not available!")
        continue

    qty = int(input("Enter quantity: "))
    portfolio[stock] = qty

for stock, qty in portfolio.items():
    value = stocks[stock] * qty
    total += value
    print(f"{stock}: {qty} shares = ${value}")

print(f"\nTotal Investment Value: ${total}")

with open("portfolio.txt", "w") as f:
    f.write(f"Total Investment: ${total}")