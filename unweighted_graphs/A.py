n = int(input())
a = []

for i in range(n):
    row = list(map(int, input().split()))
    a.append(row)

flag = True

for i in range(n):
    for j in range(n):
        if a[i][j] != a[j][i] or (i == j and a[i][j] != 0):
            flag = False

print('YES' if flag else 'NO')