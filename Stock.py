
# Simple Stock Portfolio Tracker


# Hardcoded stock prices (like a small database)
stock_prices = {
    "AAPL": 180,    # Apple
    "TSLA": 250,    # Tesla
    "GOOGL": 135,   # Google
    "AMZN": 140,    # Amazon
    "MSFT": 310     # Microsoft
}

print("=== Welcome to Stock Tracker ===")
print("Available stocks are:")
for symbol, price in stock_prices.items():
    print(f"{symbol} : ${price}")


portfolio = {}


while True:
    stock = input("\nEnter stock symbol (or type 'done' to finish): ").upper()
    
    if stock == "DONE":
        break   # stop taking inputs
    
    if stock not in stock_prices:
        print("⚠️ Invalid stock! Please choose from the list above.")
        continue
    
    try:
        qty = int(input(f"How many shares of {stock} do you want to buy? "))
    except ValueError:
        print("⚠️ Please enter a valid number for quantity!")
        continue

    # Add to portfolio
    if stock in portfolio:
        portfolio[stock] += qty   # add to existing
    else:
        portfolio[stock] = qty

# If portfolio is empty
if not portfolio:
    print("\n📂 You didnot buy any stocks.")
else:
    # Calculate total value
    print("\n📊 Your Portfolio Summary:")
    total = 0
    for symbol, qty in portfolio.items():
        price = stock_prices[symbol]
        value = price * qty
        print(f"{symbol} : {qty} shares × ${price} = ${value}")
        total += value
    
    print(f"\n💰 Total Investment Value = ${total}")

    # Optionally save result
    save = input("\nDo you want to save this summary in a file? (y/n): ").lower()
    if save == "y":
        with open("portfolio.txt", "w") as f:
            f.write("Stock Portfolio Summary\n")
            f.write("-----------------------\n")
            for symbol, qty in portfolio.items():
                price = stock_prices[symbol]
                value = price * qty
                f.write(f"{symbol} : {qty} shares × ${price} = ${value}\n")
            f.write(f"\nTotal Investment Value = ${total}\n")
        print("✅ Saved! Check portfolio.txt file.")
