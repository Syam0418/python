a = float(input("Enter first number: "))
c = float(input("Enter first number: "))
while True:
    print("\nSelect Operation")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '5':
        print("Calculator Closed")
        break

    b = float(input("Enter next number: "))

    if choice == '1':
        a = a + b + c
        print("Result =", a)

    elif choice == '2':
        a = a - b - c
        print("Result =", a)

    elif choice == '3':
        a = a * b * c
        print("Result =", a)

    elif choice == '4':
        if b != 0:
            a = a / (b / c)
            print("Result =", a)
        else:
            print("Division by zero is not allowed.")

    else:
        print("Invalid Choice")
5
