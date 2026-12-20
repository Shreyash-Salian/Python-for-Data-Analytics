
# Restaurant Menu Management System

# Creating a nested dictionary
menu = {
    "Pizza": {"price": 250, "category": "Fast Food"},
    "Burger": {"price": 120, "category": "Fast Food"},
    "Pasta": {"price": 180, "category": "Italian"},
    "Dosa": {"price": 80, "category": "South Indian"},
    "Idli": {"price": 50, "category": "South Indian"},
    "Sandwich": {"price": 100, "category": "Snacks"},
    "Paneer Tikka": {"price": 220, "category": "Starter"},
    "French Fries": {"price": 90, "category": "Snacks"}
}


# Function 1: Display all menu items
def view_menu():

    print("\n============== RESTAURANT MENU ==============")
    print(f"{'No.':<5}{'Dish Name':<20}{'Price (Rs)':<15}{'Category'}")
    print("-" * 60)

    for i, (dish, details) in enumerate(menu.items(), start=1):

        print(f"{i:<5}{dish:<20}{details['price']:<15}{details['category']}")

    print("=" * 60)


# Function 2: Filter menu by category
def filter_category():

    category = input("\nEnter category to filter: ").strip()

    found = False

    print(f"\nItems in category: {category}")
    print("-" * 40)

    for dish, details in menu.items():

        if details["category"].lower() == category.lower():

            print(f"{dish:<20} Rs {details['price']}")
            found = True

    if not found:
        print("No items found in this category.")


# Function 3: Search dish by name
def search_dish():

    search_name = input("\nEnter dish name to search: ").strip()

    found = False

    for dish, details in menu.items():

        if dish.lower() == search_name.lower():

            print("\nDish Found!")
            print("Dish Name:", dish)
            print("Price: Rs", details["price"])
            print("Category:", details["category"])

            found = True
            break

    if not found:
        print("Sorry! Dish not found in the menu.")


# Main Menu Loop
while True:

    print("\n========== MENU MANAGEMENT SYSTEM ==========")
    print("1. View All Menu Items")
    print("2. Filter Items by Category")
    print("3. Search Dish by Name")
    print("0. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":

        view_menu()

    elif choice == "2":

        filter_category()

    elif choice == "3":

        search_dish()

    elif choice == "0":

        print("\nThank you for using Restaurant Menu Management System!")
        break

    else:

        print("\nInvalid choice! Please select 0, 1, 2 or 3.")
