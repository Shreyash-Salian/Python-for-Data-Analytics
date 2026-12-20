"""
SCENARIO
You are designing a delivery tracking system. Each delivery must store the rider's name,
current GPS location, assigned order ID, and status (e.g. 'On the way'). It must also
support actions such as updating the location and marking the delivery as complete.

Question:
Justify why a class is a better design choice here than storing all of this data in
separate variables or a plain dictionary. Identify at least two OOP principles your class design
would apply and explain what each one achieves

"""

class Delivery:

    def __init__(self, rider_name, location, order_id):
        self.rider_name = rider_name
        self.location = location
        self.order_id = order_id
        self.status = "On the way"

    def update_location(self, new_location):
        self.location = new_location
        print("Location updated:", self.location)

    def mark_complete(self):
        self.status = "Completed"
        print("Delivery completed successfully!")

    def display_details(self):
        print("Rider Name:", self.rider_name)
        print("Location:", self.location)
        print("Order ID:", self.order_id)
        print("Status:", self.status)


# Creating an object
delivery1 = Delivery("Rahul", "Bardoli", 101)

delivery1.display_details()

# Updating location
delivery1.update_location("Surat")

# Completing delivery
delivery1.mark_complete()

# Displaying updated details
delivery1.display_details()


"""
- A class is a better design choice for a delivery tracking system because it combines related data and functions into a single structure.
- If we use separate variables, we need to manage each delivery's rider name, GPS location, order ID, and status individually. This becomes difficult when handling multiple deliveries.
- A dictionary can store the data together, but it does not naturally organize the actions and rules associated with each delivery.

A class allows us to:
1. Store all delivery-related information in one place.
2. Create multiple delivery objects using the same structure.
3. Define methods to update GPS locations and complete deliveries.
4. Maintain organized, reusable, and manageable code.
5. Protect data by controlling how it is accessed and modified.

- Encapsulation means combining data (attributes) and methods (functions) inside a single class.
- Abstraction means hiding internal implementation details and showing only the necessary functionality.


"""