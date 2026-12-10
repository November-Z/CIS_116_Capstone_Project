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
    print("Your cart contains:")
    for item in cart:
        for item_name, price in item.items():
            print(f"{item_name}: ${price:.2f}")

def add_to_cart(cart):
    with open("menu.json", "r") as file:
        menu = json.load(file)
    while True:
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

# Arnold's functions

def main():

    print("Welcome to the Restaurant Management System!")
    bool = True
    while bool:
        selection = input("which are you?\n(1) Customer\n(2) Kitchen Staff\n(3) Manager\n(4) Exit\nInput the number associated with your selection: ")

        if selection == '1': # Customer section of code
            customer_bool = True
            cart = [] # Initialize an empty cart for the customer
            while customer_bool:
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
                    customer_bool = False  # Exit the customer loop after checkout
                elif customer_selection == '5': # Exit to the main menu
                    customer_bool = False
                else:
                    print("Invalid input. Please try again.")

        #elif selection == '2': # Kitchen staff section of code
            # Blake's code for kitchen staff

        #elif selection == '3': # Manager section of code
            # Arnold's code for manager

        elif selection == '4': # Exit the program
            bool = False
            print("Goodbye!")

        else:
            print("Invalid input. Please try again.")
main()