# Type Conversion: Write a program that takes a string input representing a price (e.g., "45.50"), converts it to a floating-point number, adds a tax of 5%, and prints the final total.


price_input = input("Enter the price (e.g., '45.50'): ")
try:
    # Convert the string input to a float
    price = float(price_input)
    # Calculate the total price including 5% tax
    total_price = price * 1.05
    print(f"The final total after adding 5% tax is: {total_price:.2f}")
except ValueError:
    print("Invalid input. Please enter a valid price.")