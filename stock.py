def stock_portfolio_tracker():
    # Hardcoded stock prices
    stock_prices = {
        "AAPL": 180,
        "GOOGL": 135,
        "MSFT": 330,
        "TSLA": 250
    }

    total_investment = 0

    print("Available stocks and prices:")
    for stock, price in stock_prices.items():
        print(stock, ":", price)

    while True:
        stock_name = input("\nEnter stock name (or type 'done' to finish): ").upper()

        if stock_name == "DONE":
            break

        if stock_name in stock_prices:
            quantity = int(input("Enter quantity: "))
            investment = stock_prices[stock_name] * quantity
            total_investment += investment
            print("Added investment value:", investment)
        else:
            print("Stock not available.")

    print("\nTotal Investment Value:", total_investment)


# Run the program
stock_portfolio_tracker()
