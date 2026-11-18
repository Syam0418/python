a = int(input("Enter the start limit of the range: "))
b = int(input("Enter the end limit of the range: "))

print(f"Strong Numbers between {a} and {b} are:")

for n in range(a, b + 1):
    temp = n
    total_sum = 0
    while temp > 0:
        digit = temp % 10

        fact = 1
        for i in range(1, digit + 1):
            fact = fact * i

        total_sum = total_sum + fact
        temp = temp // 10
    if total_sum == n:
        print(n)
