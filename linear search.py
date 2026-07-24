found = False
en = int(input('enter the no to search'))
a=[1,6,54,7,45,7,8]
for i in a:
    if i == en:
         found = True
         break

if found:
    print("present")
else:
    print("not present")
