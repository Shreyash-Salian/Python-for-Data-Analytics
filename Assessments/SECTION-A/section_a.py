"""
SCENARIO
You are building a food delivery app that tracks four values per order: the order total (Rs
499.50), the delivery distance (7.3 km), the payment method ('UPI'), and whether the
restaurant is currently accepting orders (True).

Question: Identify the correct Python data type for each of the four values above. Then explain
why assigning the wrong type — for example, storing Rs 499.50 as an integer — would cause an
incorrect result when applying a 10% discount calculation.
"""



"""
Order total: Rs 499.50	=> float =>	e.g : order_total = 499.50
Delivery distance: 7.3 km => float	=> e.g: delivery_distance = 7.3
Payment method: 'UPI'	=> str=> e.g: payment_method = UPI => str
Restaurant accepting orders: => True => bool e.g: is_accepting_orders = True => boolean

"""

#Correct calculation
order_total = 499.50

discount = order_total * 10 / 100
final_amount = order_total - discount

print("Original amount:", order_total)
print("Discount:", discount)
print("Final amount:", final_amount)
