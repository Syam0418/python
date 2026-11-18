#Python Program to calculate Sum of Series 1²+2²+3²+….+n²

n = int(input('enter the end no:'))
temp = 0
for i in range(1,n+1):
    temp =temp + i*i


print('sum of Series 1²+2²+3²+….+n²:',temp)
