found = False
ele = int(input('enter the no to search:'))
a=[1,6,54,7,45,7,8]
a.sort()
low = 0
high = len(a)-1
while low <= high:
    mid = (low+high)//2
    if ele<a[mid]:    
        high = mid-1
    elif ele>a[mid]:   
        low = mid+1
    elif ele==a[mid]:
        found=True
        break
    
 

if found:    
    print('The Given element is present')
else:
    print('The Given element is Not present')
