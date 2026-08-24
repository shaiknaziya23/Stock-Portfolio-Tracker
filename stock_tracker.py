# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 170,
    "MSFT": 420
}

# Dictionary to store user's portfolio
portfolio = {}

# Number of stocks user wants to enter
n = int(input("How many different stocks do you want to add? "))

# Taking stock details from user
for i in range(n):

    stock_name = input("\nEnter stock name: ").upper()

    quantity = int(input("Enter quantity: "))

    # Check whether stock exists
    if stock_name in stock_prices:
        portfolio[stock_name] = quantity
    else:
        print("Stock not available in our tracker!")


# Variable to store total investment
total_investment = 0

print("\n------ STOCK PORTFOLIO ------")

# Calculate investment value
for stock, quantity in portfolio.items():

    price = stock_prices[stock]

    investment = price * quantity

    total_investment = total_investment + investment

    print("Stock:", stock)
    print("Quantity:", quantity)
    print("Price:", price)
    print("Investment Value:", investment)
    print()


# Display total investment
print("--------------------------------")
print("Total Investment Value:", total_investment)
print("--------------------------------")


# Ask user whether to save the result
save = input("\nDo you want to save the result? (yes/no): ").lower()

if save == "yes":

    file = open("portfolio.txt", "w")

    file.write("STOCK PORTFOLIO TRACKER\n")
    file.write("-------------------------\n")

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]
        investment = price * quantity

        file.write(
            stock +
            " | Quantity: " + str(quantity) +
            " | Price: " + str(price) +
            " | Value: " + str(investment) +
            "\n"
        )

    file.write("-------------------------\n")
    file.write("Total Investment: " + str(total_investment))

    file.close()

    print("Portfolio saved successfully in portfolio.txt!")

else:
    print("Portfolio not saved.")