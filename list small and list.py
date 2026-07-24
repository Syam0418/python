a = []
n = int(input('enter the list range'))

for i in range(n):
    b = int(input('enter the list elements'))
    a.append(b)

a.sort()
print('small',a[0])
print('large',a[-1])                 
