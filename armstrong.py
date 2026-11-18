n = int(input("Enter a number: "))

temp = n
digits = len(str(n))
sum = 0

while temp > 0:
    digit = temp % 10
    sum = sum + digit ** digits
    temp = temp // 10
    print(sum)

if sum == n:
    print(n, "is an Armstrong number")
else:
    print(n, "is not an Armstrong number")
