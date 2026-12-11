import json

# Evan's functions

def print_menu():
    with open("menu.json", "r") as file:
        menu = json.load(file)
    for category, menu_items in menu.items():
        print()
        print(category)
        for item, price in menu_items.items():
            print(f"{item}: ${price:.2f}")

def print_cart(cart):
    print()
    print("Your cart contains:")
    for item in cart:
        for item_name, price in item.items():
            print(f"{item_name}: ${price:.2f}")

def add_to_cart(cart):
    with open("menu.json", "r") as file:
        menu = json.load(file)
    while True:
        print()
        item_to_add = input("Enter the name of the item you want to add to your cart: ")

        # Check ALL categories before saying "not found"
        for menu_items in menu.values():
            for menu_item, price in menu_items.items():
                if menu_item.lower() == item_to_add.lower():
                    cart.append({menu_item: price})
                    print(f"{menu_item} has been added")
                    return cart  # Return the updated cart after adding the item
        print("Item not found in the menu. Please try again.")

# Blake's functions

def print_orders(orders):
    for i in range(len(orders)):
        items = []
        print(f"{i+1}.", end=" ")

        order = list(orders[i])
        for item in order:
            for key in item:
                items.append(key)
        print(items)
        print()


# Arnold's functions

def add_menu_item():
    with open("menu.json", "r") as file:
        menu = json.load(file)

    category = input("Enter the category: ")
    item_name = input("Enter the item name: ")
    price = input("Enter the price: ")
    if price.isdigit():
        price = float(price)
    else:
        print("The answer is invalid")


    if category in menu:
        if item_name not in menu[category]:
            price = float(input("Enter the price: "))

            if price >= 0:
                menu[category][item_name] = price

                with open("menu.json", "w") as file:
                    json.dump(menu, file, indent=4)

                print("Item added successfully!")
            else:
                print("Invalid price.")
        else:
            print("Item already exists.")
    else:
        print("Category doesn't exist.")

def remove_menu_item():
    print("Remove Menu Item")
    with open("menu.json", "r") as file:
            menu = json.load(file)
    
    category = input("Enter the category: ")
    item_name = input("Enter the item name: ")

    if category in menu:
        if item_name in menu[category]:
            del menu[category][item_name]
            with open("menu.json", "w") as file:
                    json.dump(menu, file, indent=4)
            print("Item removed successfully!")
        else:
            print("Item doesn't exist")
    else:
        print("Category doesn't exist")
    

def update_price():
    print("Update Price")
    with open("menu.json", "r") as file:
        menu = json.load(file)
        
    category = input("Enter the category: ")
    item_name = input("Enter the item name: ")

    if category in menu:
        if item_name in menu[category]:
            print(f"Current price: ${menu[category][item_name]:.2f}")
            new_price = float(input("Enter the new price:"))
            if new_price >= 0:
                menu[category][item_name] = new_price
                with open("menu.json", "w") as file:
                    json.dump(menu, file, indent=4)
                print("Price upated!")
            else:
                 print("Invalid Price")
        else:
            print("Invalid item name")
    else:
        print("invliad category name")

def set_discount():
    print("Set Discount")
    with open("menu.json", "r") as file:
        menu = json.load(file)
    print_menu()
    discount = float(input("Enter the discount(0 - 100%): "))
    if discount >= 0 and discount <= 100:
        discount_factor = 1 - discount/100
        for category in menu:
            for item in menu[category]:
                menu[category][item] = menu[category][item] * discount_factor
        with open("menu.json", "w") as file:
            json.dump(menu, file, indent=4)

        print("Discounted applied")
    else:
        print("Invalid number")

def manager_system():
    manager_system_state = 0

    while manager_system_state == 0:
        print("===== Manager System =====")
        print("1. View Menu")
        print("2. Add Menu Item")
        print("3. Remove Menu Item")
        print("4. Update Price")
        print("5. Set Discount")
        print("6. Return to Main Menu")

        menu_selection = input("Please enter your selection: ")

        if menu_selection == "1":
            print_menu()

        elif menu_selection == "2":
            add_menu_item()

        elif menu_selection == "3":
            remove_menu_item()

        elif menu_selection == "4":
            update_price()

        elif menu_selection == "5":
            set_discount()

        elif menu_selection == "6":
            manager_system_state = 1

        else:
            print("Invalid input. Please try again.")

# Main 
def main():
    orders = []
    print("Welcome to the Restaurant Management System!")
    bool = True
    while bool:
        print()
        selection = input("which are you?\n(1) Customer\n(2) Kitchen Staff\n(3) Manager\n(4) Exit\nInput the number associated with your selection: ")

        if selection == '1': # Customer section of code
            customer_bool = True
            cart = [] # Initialize an empty cart for the customer
            while customer_bool:
                print()
                customer_selection = input("What would you like to do?\n(1) View Menu\n(2) Select Item to Add to Cart\n(3) View Cart\n(4) Checkout\n(5) Exit\nInput the number associated with your selection: ")
                if customer_selection == '1': # Print the menu
                    print_menu()
                elif customer_selection == '2': # Asks what item the customer wants to add to their cart
                    cart = add_to_cart(cart)
                elif customer_selection == '3': # Shows the customer their cart
                    # Code to view cart
                    print_cart(cart)
                elif customer_selection == '4': # Checkout
                    print_cart(cart)
                    total = sum(price for item in cart for price in item.values())
                    print(f"Your total is: ${total:.2f}")
                    print(f"Thank you for your order!")
                    orders.append(cart)
                    customer_bool = False  # Exit the customer loop after checkout
                elif customer_selection == '5': # Exit to the main menu
                    customer_bool = False
                else:
                    print("Invalid input. Please try again.")

        #elif selection == '2': # Kitchen staff section of code
            # Blake's code for kitchen staff

        elif selection == '2':
            chef = True
            while chef:
                print()
                
                if len(orders) > 0:
                    print("Current orders: ")
                    print_orders(orders)
                        
                    print("Which order would you like to work on?", end=" ")
                    order = int(input())
                    if order in range(1,len(orders)+1):
                        orders.pop(order-1)
                    else:
                        print("Invalid order ID")

                else:
                    print("You are caught up.")
                    chef = False

        #elif selection == '3': # Manager section of code
            # Arnold's code for manager
        elif selection == '3':
            manager_system()

        elif selection == '4': # Exit the program
            bool = False
            print("Goodbye!")

        else:
            print("Invalid input. Please try again.")
main()
