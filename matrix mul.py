a = [[1,2,3],
     [4,5,6],
     [7,8,9]]

b = [[1,2,3],
     [4,5,6],
     [7,8,9]]

c = [[0,0,0],
     [0,0,0],
     [0,0,0]]

# Matrix Multiplication
print('a[i][k]')
for i in range(3):
    for k in range(3):
        print(a[i][k], end=' ')
    print()

print('b[k][j]')
for j in range(3):
    for k in range(3):
        print(b[k][j], end=' ')
    print()

for i in range(3):
    for j in range(3):
        for k in range(3):
            print('c[i][j]')
            print(c[i][j], end=' ')
            c[i][j] = c[i][j] + a[i][k] * b[k][j]
            print('c[i][j]')
            print(c[i][j], end=' ')
print("MATRIX-A * MATRIX-B :")

for i in range(3):
    for j in range(3):
        print(c[i][j], end=' ')
    print()
