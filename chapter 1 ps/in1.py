inventory = {}

while True:
    print("\n==============================")
    print("  INVENTORY MANAGEMENT SYSTEM")
    print("==============================")
    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Update Quantity")
    print("5. Delete Product")
    print("6. Exit")
    print("------------------------------")
    
    try:
        choice = int(input("Enter Choice (1-6): "))
    except ValueError:
        print("Invalid input! Please enter a number between 1 and 6.")
        continue

  
    if choice == 1:
        pid = input("Enter Product ID: ").strip()
        if not pid:
            print(" Product ID cannot be empty.")
            continue
            
        pname = input("Enter Product Name: ").strip()
        
        try:
            qty = int(input("Enter Quantity: "))
            if qty < 0:
                print("Quantity cannot be negative.")
                continue
            inventory[pid] = [pname, qty]
            print(f" Product '{pname}' Added Successfully.")
        except ValueError:
            print(" Invalid quantity! Please enter a valid whole number.")

    
    elif choice == 2:
        print("\n--- Product List ---")
        if not inventory:
            print("The inventory is currently empty.")
        else:
            
            print(f"{'ID':<10} {'Name':<20} {'Quantity':<10}")
            print("-" * 43)
            for pid, data in inventory.items():
                print(f"{pid:<10} {data[0]:<20} {data[1]:<10}")

    
    elif choice == 3:
        pid = input("Enter Product ID to search: ").strip()
        if pid in inventory:
            print("\n Product Found:")
            print(f"Name: {inventory[pid][0]}")
            print(f"Quantity: {inventory[pid][1]}")
        else:
            print(" Product Not Found.")
    
    elif choice == 4:
        pid = input("Enter Product ID to update: ").strip()
        if pid in inventory:
            try:
                qty = int(input("Enter New Quantity: "))
                if qty < 0:
                    print(" Quantity cannot be negative.")
                    continue
                inventory[pid][1] = qty
                print(f" Quantity for ID '{pid}' updated successfully.")
            except ValueError:
                print(" Invalid quantity! Please enter a valid whole number.")
        else:
            print(" Product Not Found.")
    
    elif choice == 5:
        pid = input("Enter Product ID to delete: ").strip()
        if pid in inventory:
            deleted_item = inventory.pop(pid) 
            print(f"️ Product '{deleted_item[0]}' Deleted Successfully.")
        else:
            print(" Product Not Found.")

    
    elif choice == 6:
        print("\nThank you for using the Inventory Management System. Goodbye!")
        break

    else:
        print(" Invalid Choice! Please select an option from 1 to 6.")
