a = int(input('enter noof varibles'))
b =input('enter the required o/p')

for i in range(1, a+1,1):
    print(i*b)
    
for i in range(a, 0,-1):
    print(i*b)


for i in range(1, a + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()
