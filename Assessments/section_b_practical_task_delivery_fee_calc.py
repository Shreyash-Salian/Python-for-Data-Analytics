order_value = float(input("Enter the order value(Rs):"))
distance = float(input("Enter delivery distance (km) :"))

if order_value < 0 or distance < 0:
    print("Error : Order value or distance can be negative.")

else:
    
    if order_value >= 500:
        delivery_fee = 0

    elif distance <= 5:
        delivery_fee = 30

    elif distance > 5:
        delivery_fee = 60
 
    final_amount = order_value + delivery_fee
    print("\n--------- FOOD DELIVERY BILL-----------------")
    print(f"Item total : ₹{order_value}")
    print(f"Delivery charge: ₹{delivery_fee}")
    print("-----------------------------------------------")
    print(f"Final Amount : ₹{final_amount}")
    print("-----------------------------------------------")
