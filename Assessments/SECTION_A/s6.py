"""
SCENARIO
You are debugging a delivery cost calculator. When a user types 'two hundred' instead
of a number for the order amount, the program crashes with an unhandled exception.

Question:
Describe how you would use a try-except block to handle this error gracefully. Name
the specific exception type you would catch, and explain how you would structure the code so
the program asks the user to re-enter the value instead of terminating.

"""

while True:

    try:
        amount = float(input("Enter order amount: "))

        if amount <= 0:
            print("Please enter an amount greater than zero.")
            continue

        print("Order amount:", amount)
        break

    except ValueError:
        print("Invalid input! Please enter a numeric value.")


"""
We can use a try-except block to handle the error gracefully.
- try: Contains the code that might generate an error.
- except: Handles the error if it occurs.
- ValueError: The specific exception raised when an invalid value is converted into a number.
"""