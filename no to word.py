import inflect

def number_to_words(number):
    p = inflect.engine()

    words = p.number_to_words(number)
    words = words.replace(",", "")
    words = words.replace("-", " ")
    words = words.replace(" and", "")

    return words

number = int(input("Enter a number: "))
print("In words:", number_to_words(number))
