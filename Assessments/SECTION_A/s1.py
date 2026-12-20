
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