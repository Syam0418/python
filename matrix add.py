# Input matrix size
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

# Input Matrix A
a = []
print("\nEnter Matrix A elements:")
for i in range(rows):
    row = []
    for j in range(cols):
        value = int(input(f"A[{i}][{j}] = "))
        row.append(value)
    a.append(row)

# Input Matrix B
b = []
print("\nEnter Matrix B elements:")
for i in range(rows):
    row = []
    for j in range(cols):
        value = int(input(f"B[{i}][{j}] = "))
        row.append(value)
    b.append(row)

# Display Matrix A
print("\nMATRIX-A :")
for i in range(len(a)):
    for j in range(len(a[0])):
        print(a[i][j], end=' ')
    print()

# Display Matrix B
print("\nMATRIX-B :")
for i in range(len(b)):
    for j in range(len(b[0])):
        print(b[i][j], end=' ')
    print()

# Matrix Addition
print("\nMATRIX-A+B :")

if len(a) != len(b) or len(a[0]) != len(b[0]):
    print('both matrices should have same order soMatrix addition is not possible ')
else:
    for i in range(0,len(a),1): 
        for j in range(0,len(a[0]),1):  
            print(a[i][j]+b[i][j], end= ' ')
        print()
