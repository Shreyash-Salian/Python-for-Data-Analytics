"""
SCENARIO
You are working on an order history feature that must save completed delivery orders to
a JSON file so the system can reload all orders when the app restarts.

Question:
Describe the complete Python sequence to write a single order dictionary to a JSON
file and read it back. What exception is raised if the file does not exist at read time, and how
should your program handle it so the app starts cleanly on its first run?

"""

import json

order = {
    "order_id": "T101",
    "customer_name": "Rahul",
    "restaurant": "Gujarati Thali House",
    "order_amount": 499.50,
    "payment_method": "UPI",
    "delivery_status": "Completed"
}

with open("orders.json", "w") as file:
    json.dump(order, file, indent=4)

print("Order saved successfully!")


with open("orders.json", "r") as file:
    saved_order = json.load(file)

print(saved_order)
print("Order ID:", saved_order["order_id"])
print("Order Amount:", saved_order["order_amount"])


with open("orders.json", "r") as file:
    saved_order = json.load(file)

"""
- JSON stands for JavaScript Object Notation. It is a format used to store and exchange data.
- In Python, we use the built-in json module to save Python dictionaries into JSON files and read JSON data back.
- json.dump() to write Python data into a JSON file.
- open() opens or creates the file.
- "w" means write mode.
- json.dump() converts the dictionary into JSON format and writes it into the file.
- indent=4 makes the JSON file readable.
- with automatically closes the file.
- Use json.load() to read JSON data and convert it back into a Python dictionary.
- Python raises a FileNotFoundError if you try to open a file in read mode that does not exist.
- Use try-except to handle the missing file. If the file does not exist, initialize an empty list of orders so the application can start normally.
"""