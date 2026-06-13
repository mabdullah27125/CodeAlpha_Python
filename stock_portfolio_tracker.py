

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_value = 0

print("=" * 40)
print("      STOCK PORTFOLIO TRACKER")
print("=" * 40)

while True:
    stock = input("\nEnter Stock Symbol (or 'done'): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available.")
        continue

    try:
        quantity = int(input("Enter Quantity: "))
    except ValueError:
        print("Invalid quantity.")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity

print("\nYour Portfolio")
print("-" * 40)

for stock, qty in portfolio.items():
    value = stock_prices[stock] * qty
    total_value += value

    print(
        f"{stock:10} Qty: {qty:<5} "
        f"Price: ${stock_prices[stock]:<5} "
        f"Value: ${value}"
    )

print("-" * 40)
print(f"Total Investment Value: ${total_value}")

save = input("\nSave report to file? (y/n): ").lower()

if save == 'y':
    with open("portfolio_report.txt", "w") as file:
        file.write("STOCK PORTFOLIO REPORT\n")
        file.write("=" * 40 + "\n")

        for stock, qty in portfolio.items():
            value = stock_prices[stock] * qty
            file.write(
                f"{stock} | Qty:{qty} | "
                f"Price:${stock_prices[stock]} | "
                f"Value:${value}\n"
            )

        file.write("\n")
        file.write(f"Total Value: ${total_value}")

    print("Report saved as portfolio_report.txt")

print("Thank you for using Portfolio Tracker!")