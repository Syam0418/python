age = int(input('enter the persons age'))

if age <= 12:
    print('kids')
elif age > 12 and age <= 18:
    print("teenage")
elif age > 18 and age <= 30:
    print("younage")
elif age > 30 and age <= 60:
    print("middle age")
elif age > 60 and age <= 100:
    print("old age")
else:
    print("records not avilable")

          
