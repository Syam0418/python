a = int(input("enter the person's birth year:"))
y = int(input("enter the desired year:"))

age = y - a
if a  <= y:
    print("given person's age as per given year:", age)

else:
    print("enter value less than desired year")
