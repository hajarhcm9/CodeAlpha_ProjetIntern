STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "AMZN": 150,
    "GOOGL": 140,
    "MSFT": 320
}

def stock_tracker():
    print("📈 Welcome to Stock Portfolio Tracker")
    portfolio = {}
    total = 0

    while True:
        stock = input("Enter stock name (or 'stop' to quit): ").upper()

        if stock == "STOP":
            break

        if stock not in STOCK_PRICES:
            print("❌ Unknown stock! Available:", list(STOCK_PRICES.keys()))
            continue

        quantity = int(input(f"Enter quantity of {stock}: "))

        price = STOCK_PRICES[stock]
        total += price * quantity
        portfolio[stock] = portfolio.get(stock, 0) + quantity

    print("\n💼 Your Portfolio:")
    for s, q in portfolio.items():
        print(f"{s}: {q} shares = {q * STOCK_PRICES[s]} USD")

    print("\n💰 Total Investment Value:", total, "USD")

    # Optionally save to file
    save = input("Do you want to save the result in CSV? (y/n): ").lower()
    if save == "y":
        with open("portfolio.csv", "w") as f:
            f.write("Stock,Quantity,Value\n")
            for s, q in portfolio.items():
                f.write(f"{s},{q},{q * STOCK_PRICES[s]}\n")
        print("📁 Saved as portfolio.csv")

if __name__ == "__main__":
    stock_tracker()
