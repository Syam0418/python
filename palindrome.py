n = int(input("Enter a number: "))

for i in range(1, n + 1):
    temp = i
    reversed_num = 0
    
    while temp > 0:
        reversed_num = reversed_num * 10 + temp % 10
        temp = temp // 10
        print("temp",temp,"reversed_num",reversed_num,"i value",i)
    if i == n:
        if i == reversed_num:
            print(i, "is a palindrome ")
        else:
            print(i, "is not a palindrome and reversed number is", reversed_num)
