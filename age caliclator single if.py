i =int(input("Enter the age: "))
print("You are a child." if i > 0 and i <= 12 else 
      "You are a teenager." if i > 12 and i <= 18 else 
      "You are an adult." if i > 18 and i <= 60 else
      "You are a senior citizen." if i>60 and i<=100 else
      'no records founds on')
