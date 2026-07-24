inventory = {}

while True:
    print('\n\n ========== INVENTORY MANAGEMENT SYSTEM ======')
    print('1. Add Item')
    print('2. View Inventory')
    print('3. Update Quantity')
    print('4. Delete Item')
    print('5. Search Item')
    print('6. Exit')
    
    choice = int(input('Enter Your choice: '))
    
    if choice == 1:
        name = input("Enter item name: ")
        qty = int(input("Enter quantity: "))
        # If the item already exists, add to the existing quantity
        if name in inventory:
            inventory[name] += qty
        else:
            inventory[name] = qty
        print(f"Successfully added {qty} of '{name}'.")
        
    elif choice == 2:
        if not inventory:
            print("Your inventory is empty.")
        else:
            print("\n--- Current Inventory ---")
            for name, qty in inventory.items():
                print(f"Item: {name} | Quantity: {qty}")
                
    elif choice == 3:
        name = input("Enter the item name to update: ")
        if name in inventory:
            new_qty = int(input(f"Enter new quantity for '{name}': "))
            inventory[name] = new_qty
            print(f"Updated '{name}' quantity to {new_qty}.")
        else:
            print(f"Item '{name}' not found in inventory.")
            
    elif choice == 4:
        name = input("Enter the item name to delete: ")
        if name in inventory:
            del inventory[name]
            print(f"'{name}' has been deleted from the inventory.")
        else:
            print(f"Item '{name}' not found.")
            
    elif choice == 5:
        name = input("Enter the item name to search: ")
        if name in inventory:
            print(f"Found! Item: {name} | Quantity: {inventory[name]}")
        else:
            print(f"Item '{name}' is not in the inventory.")
            
    elif choice == 6:
        print("Exiting Inventory Management System. Goodbye!")
        break
        
    else:
        print("Invalid choice! Please enter a number between 1 and 6.")
