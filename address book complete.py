# ==========================
# Address Book System
# ==========================

address_book = {}

while True:
    print("\n========== ADDRESS BOOK ==========")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Update Contact")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    # ---------------- Add Contact ----------------
    if choice == 1:
        fields = ["name", "house_no", "area", "pincode", "phone", "city"]

        values = [
            input("Enter Name       : ").title(),
            input("Enter House No   : "),
            input("Enter Area       : ").title(),
            int(input("Enter Pincode    : ")),
            int(input("Enter Phone No   : ")),
            input("Enter City       : ").title()
        ]

        contact = {k: v for k, v in zip(fields, values)}

        if contact["name"] in address_book:
            print("Contact already exists.")
        else:
            address_book[contact["name"]] = contact
            print("Contact Added Successfully!")

    # ---------------- View Contacts ----------------
    elif choice == 2:
        if not address_book:
            print("No Contacts Found.")
        else:
            print("\n========== CONTACT LIST ==========")

            contact_list = [
                f"""
Name      : {v['name']}
House No  : {v['house_no']}
Area      : {v['area']}
Pincode   : {v['pincode']}
Phone No  : {v['phone']}
City      : {v['city']}
------------------------------------"""
                for v in address_book.values()
            ]

            print("\n".join(contact_list))

    # ---------------- Search Contact ----------------
    elif choice == 3:
        search = input("Enter Name to Search: ").title()

        result = {
            k: v for k, v in address_book.items()
            if k == search
        }

        if result:
            for details in result.values():
                print("\nContact Found")
                print("---------------------------")
                print(f"Name      : {details['name']}")
                print(f"House No  : {details['house_no']}")
                print(f"Area      : {details['area']}")
                print(f"Pincode   : {details['pincode']}")
                print(f"Phone No  : {details['phone']}")
                print(f"City      : {details['city']}")
        else:
            print("Contact Not Found.")

    # ---------------- Delete Contact ----------------
    elif choice == 4:
        delete = input("Enter Name to Delete: ").title()

        if delete in address_book:
            address_book = {
                k: v for k, v in address_book.items()
                if k != delete
            }
            print("Contact Deleted Successfully!")
        else:
            print("Contact Not Found.")

    # ---------------- Update Contact ----------------
    elif choice == 5:
        update = input("Enter Name to Update: ").title()

        if update in address_book:

            print("\nPress Enter to keep the old value.\n")

            house = input(f"House No ({address_book[update]['house_no']}): ")
            area = input(f"Area ({address_book[update]['area']}): ")
            pin = input(f"Pincode ({address_book[update]['pincode']}): ")
            phone = input(f"Phone No ({address_book[update]['phone']}): ")
            city = input(f"City ({address_book[update]['city']}): ")

            if house:
                address_book[update]["house_no"] = house

            if area:
                address_book[update]["area"] = area.title()

            if pin:
                address_book[update]["pincode"] = int(pin)

            if phone:
                address_book[update]["phone"] = int(phone)

            if city:
                address_book[update]["city"] = city.title()

            print("Contact Updated Successfully!")

        else:
            print("Contact Not Found.")

    # ---------------- Exit ----------------
    elif choice == 6:
        print("\nThank You for using Address Book.")
        break

    # ---------------- Invalid Choice ----------------
    else:
        print("Invalid Choice! Please try again.")
