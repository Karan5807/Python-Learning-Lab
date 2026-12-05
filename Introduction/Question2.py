# User Input & Output: Write a program that asks the user for their name and age, then prints a greeting message displaying both values.



from datetime import datetime


userName = input("Please enter your name: ")
while True:
    dob_input = input("Enter your Date of Birth (DD/MM/YYYY): ")
    try:
        # Parse the string into a datetime object
        dob = datetime.strptime(dob_input, "%d/%m/%Y").date()
        print(f"Date of Birth saved: {dob}")
        break
    except ValueError:
        print("Invalid format or date. Please use DD/MM/YYYY (e.g., 15/08/1995).")

print(f"Hello, {userName}! You are {datetime.now().date().year - dob.year} years old.")
print(f"Your date of birth is: {dob}")