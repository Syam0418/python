vowel_list = ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]
s = input("Enter Any String: ")

alphabets_count = 0
digits_count = 0
spaces_count = 0
symbols_count = 0
vcount = 0

for i in s:
    if i in vowel_list:  
        vcount += 1
        alphabets_count += 1  
    elif i.isalpha():  
        alphabets_count += 1
    elif i.isdigit():
        digits_count += 1
    elif i.isspace():
        spaces_count += 1
    else:
        symbols_count += 1

print(f"No. of Alphabets = {alphabets_count}")
print(f"No. of vowels = {vcount}")
print(f"No. of Digits = {digits_count}")
print(f"No. of Blank spaces = {spaces_count}")
print(f"No. of Special Symbols = {symbols_count}")
