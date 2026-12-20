"""
SCENARIO
You are developing a restaurant menu system. A teammate suggests storing the menu
as a list of tuples like [('Paneer Burger', 180, 'Snacks'), ('Masala Dosa', 90, 'Breakfast')],
while you prefer a dictionary where each dish name is the key.

Question: Compare these two data structures for looking up a dish price by name. Which gives
faster and more readable access, and why? Describe one limitation of the list-of-tuples
approach that the dictionary design solves.


"""



# Using tuples
menu = [
    ('Paneer Burger', 180, 'Snacks'),
    ('Masala Dosa', 90, 'Breakfast'),
    ('Veg Pizza', 250, 'Snacks')
]

# Find the price by searching through the list
for dish in menu:
    if dish[0] == 'Paneer Burger':
        print("Price:", dish[1])


# Using dictionary==================================
menu = {
    'Paneer Burger': {'price': 180, 'category': 'Snacks'},
    'Masala Dosa': {'price': 90, 'category': 'Breakfast'},
    'Veg Pizza': {'price': 250, 'category': 'Snacks'}
}

print("Price:", menu['Paneer Burger']['price'])


"""
Dictionary is generally faster and more readable.
- Faster: A dictionary provides average O(1) lookup time, while a list of tuples requires O(n) searching in the worst case.
- More readable: Dictionary keys clearly identify the information, such as 'price' and 'category', instead of relying on tuple positions.

One limitation solved by dictionaries
In a list of tuples, you must manually search through records to find a dish. As the menu grows, this becomes less efficient.

A dictionary solves this by allowing direct access using the dish name as the key.


"""
