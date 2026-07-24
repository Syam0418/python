#Write a Python program which accepts a sequence of comma-separated numbers from the user and generates a list.
numbers = input("Enter a sequence of comma-separated numbers: ")
number_list = numbers.split(',')
print("Generated list:", number_list)