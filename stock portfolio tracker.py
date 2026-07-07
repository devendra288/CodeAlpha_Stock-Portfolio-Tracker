stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 150,
    "AMZN": 170
}

total_investment = 0

print("Stock Portfolio Tracker")

while True:
    stock_name = input("Enter Stock Name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stocks:
        quantity = int(input("Enter Quantity: "))
        value = stocks[stock_name] * quantity
        total_investment += value

        print("Investment Value =", value)

    else:
        print("Stock not available.")

print("\nTotal Investment =", total_investment)

file = open("portfolio.txt", "w")
file.write("Total Investment = " + str(total_investment))
file.close()

print("Data saved in portfolio.txt")