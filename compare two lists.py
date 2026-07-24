a = [11,22,33,445,55,66,4]
b = [11,22,44,45,55,66,3]
c = []
for i in a:
    for j in b:
        if (i==j):
            c.append(i)

print(c)
