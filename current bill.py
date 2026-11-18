CR = float(input("Enter the current reading: "))
PR = float(input("Enter the previous reading: "))

m = int(input("Enter 0 for residential and other numbers for commercial: "))

UC = CR - PR

if m == 0:
    print("Hello residential power user. Here is your bill and breakup")
    if UC <= 50:
        print("Your current bill is:", UC * 3.25, "rupees")

    elif UC <= 100:
        print("Your current bill is:", UC * 4.80, "rupees")

    elif UC <= 200:
        print("Your current bill is:", UC * 6.30, "rupees")

    elif UC <= 300:
        print("Your current bill is:", UC * 7.40, "rupees")

    elif UC <= 999999:
        print("Your current bill is:", UC * 8.50, "rupees")

    else:
        print("Units limit exceeded. Contact nearest office or customer care.")

    print("Total consumed units are:", UC)

else:
    print("Hello commercial power user. Here is your bill and breakup")
    print("Your current bill is:", UC * 8.20, "rupees")
    print("Total consumed units are:", UC)
