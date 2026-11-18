cart = []

while True:
    print("\n1. Add items to cart")
    print("2. Remove items from cart")
    print("3. View cart")
    print("4. Checkout")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        items = input("Enter items separated by commas: ").split(",")

        for item in items:
            item = item.strip()        # Remove extra spaces
            cart.append(item)
            print(item, "has been added to your cart.")

    elif choice == '2':
        items = input("Enter items to remove (comma separated): ").split(",")

        for item in items:
            item = item.strip()
            if item in cart:
                cart.remove(item)
                print(item, "has been removed from your cart.")
            else:
                print(item, "is not in your cart.")

    elif choice == '3':
        if len(cart) == 0:
            print("Your cart is empty.")
        else:
            print("\nYour cart contains:")
            for item in cart:
                print("-", item)

    elif choice == '4':
        if len(cart) == 0:
            print("Your cart is empty.")
        else:
            print("\nProceeding to checkout...")
            print("Purchased items:")
            for item in cart:
                print("-", item)
            cart.clear()
            print("Thank you for shopping!")

    elif choice == '5':
        print("Thank you for shopping with us!")
        break

    else:
        print("Invalid choice. Please try again.")