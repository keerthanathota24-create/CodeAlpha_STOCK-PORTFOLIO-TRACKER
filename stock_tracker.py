# Simple Stock Portfolio Tracker

# Stock prices dictionary
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 200,
    "AMZN": 150
}

total = 0

print("=== Stock Portfolio Tracker ===")

while True:

    stock = input("Enter stock name (or type exit): ").upper()

    # Exit condition
    if stock == "EXIT":
        break

    # Check if stock exists
    if stock in stocks:

        quantity = int(input("Enter quantity: "))

        amount = stocks[stock] * quantity

        total = total + amount

        print("Total for", stock, "=", amount)

    else:
        print("Stock not found!")

# Final total
print("\nTotal Investment =", total)

# Save result into file
with open("portfolio.txt", "w") as file:
    file.write("Total Investment = " + str(total))

print("Portfolio saved successfully!")