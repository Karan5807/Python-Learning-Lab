# Variable Swapping: Write a program to swap the values of two variables (a = 5 and b = 10) without using a third temporary variable.
# Initialize the variables

num1 = 5

num2 = 10

# Swap the values without using a third variable
num1 = num1 + num2   # num1 becomes  num1 store addition of 5 and 10 = (15)
num2 = num1 - num2   # num2 becomes 5
num1 = num1 - num2   # num1 becomes 10

print(f"After swapping: num1 = {num1}, num2 = {num2}")