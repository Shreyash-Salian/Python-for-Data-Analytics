"""
Build a console program that calculates and displays the final bill for a food delivery order
based on order value and delivery distance.
Prompt the user to enter the order value (Rs ) and delivery distance (km) as separate inputs.
Apply these fee rules using conditional statements: free delivery if order value >= Rs 500; Rs 30
fee if distance <= 5 km; Rs 60 fee if distance > 5 km.
Display the item total, delivery fee, and final amount payable in a clearly formatted output.
Handle the case where the user enters a negative distance or negative order value by printing
an appropriate error message and stopping execution.

"""

# Food Delivery Bill Calculator

# Taking input from the user
order_value = float(input("Enter order value (Rs): "))
distance = float(input("Enter delivery distance (km): "))

# Validating input
if order_value < 0 or distance < 0:
    print("Error: Order value and delivery distance cannot be negative.")

else:

    # Calculating delivery fee
    if order_value >= 500:
        delivery_fee = 0

    elif distance <= 5:
        delivery_fee = 30

    else:
        delivery_fee = 60

    # Calculating final bill
    final_amount = order_value + delivery_fee

    # Displaying bill
    print("\n========== FOOD DELIVERY BILL ==========")
    print(f"Item Total       : Rs {order_value:.2f}")
    print(f"Delivery Fee     : Rs {delivery_fee:.2f}")
    print("----------------------------------------")
    print(f"Final Amount     : Rs {final_amount:.2f}")
    print("========================================")
