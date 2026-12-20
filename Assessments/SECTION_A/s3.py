"""
SCENARIO
You are writing a delivery fee calculator that applies three different fee rules: no charge
if the order value is Rs 500 or more, Rs 30 fee if distance is 5 km or less, and Rs 60 fee for
distances above 5 km. A colleague proposes writing this as a single lambda function.

Question: Explain why a named function defined with def is more appropriate than a lambda
for this multi-condition fee logic. Then describe one specific situation inside this same app where
a lambda would genuinely be the better choice.


"""

def calculate_delivery_fee(order_value, distance):

    if order_value >= 500:
        return 0

    elif distance <= 5:
        return 30

    else:
        return 60


print("Delivery fee:", calculate_delivery_fee(600, 7))
print("Delivery fee:", calculate_delivery_fee(400, 4))
print("Delivery fee:", calculate_delivery_fee(300, 8))


"""
Why not lambda?
- Lambda is designed for short, single-expression functions.
- It does not support regular multi-statement if-elif-else blocks.
- Complex conditional expressions inside lambda become difficult to read and maintain.

2. When is lambda better in the same app?
Suppose the delivery app has multiple orders, and you want to sort them by order value.

A lambda is suitable because sorting by one field is a simple operation.
"""

orders = [
    ("T101", 450),
    ("T102", 700),
    ("T103", 300),
    ("T104", 550)
]

sorted_orders = sorted(orders, key=lambda order: order[1])

print(sorted_orders)
