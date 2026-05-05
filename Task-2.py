# -----------------------------------------------
# Stock Portfolio Tracker
# -----------------------------------------------
# This program allows the user to:
# 1. Enter stock names and quantities
# 2. Calculate total investment based on fixed prices
# 3. Save the result into a text file
# -----------------------------------------------


# Dictionary to store stock prices (hardcoded values)
stock_prices = {
    "AAPL": 180,   # Apple stock price
    "TSLA": 250,   # Tesla stock price
    "GOOG": 2800,  # Google stock price
    "MSFT": 300    # Microsoft stock price
}

# Variable to store total investment amount
total_investment = 0

# Display welcome message
print("Welcome to Stock Portfolio Tracker")

# Infinite loop to take multiple stock inputs
while True:

    # Take stock name input from user
    stock = input("\nEnter stock name (or type 'done' to finish): ").upper()

    # Check if user wants to exit
    if stock == "DONE":
        break  # Exit loop

    # Check if entered stock exists in dictionary
    if stock not in stock_prices:
        print("Stock not available!")
        print("Available stocks:", ", ".join(stock_prices.keys()))
        continue  # Skip remaining code and restart loop

    try:
        # Take quantity input from user
        quantity = int(input("Enter quantity: "))

        # Check if quantity is valid (greater than 0)
        if quantity <= 0:
            print("Quantity must be greater than 0")
            continue  # Restart loop

        # Calculate investment for this stock
        investment = stock_prices[stock] * quantity

        # Add this investment to total investment
        total_investment += investment

        # Display added amount
        print(f" Added ₹{investment} to your portfolio.")

    except ValueError:
        # Handle case when user enters invalid number
        print("Please enter a valid number!")

# After loop ends, display total investment
print("\n Total Investment Value: ₹", total_investment)

# Save result into a text file using UTF-8 encoding (fixes ₹ error)
try:
    # Open file in write mode
    with open("portfolio.txt", "w", encoding="utf-8") as file:
        
        # Write heading
        file.write("Stock Portfolio Summary\n")
        file.write("-----------------------\n")
        
        # Write total investment
        file.write(f"Total Investment Value: ₹{total_investment}\n")

    # Success message
    print("Portfolio saved successfully in 'portfolio.txt'")

except Exception as e:
    # Handle any file-related errors
    print("Error saving file:", e)
