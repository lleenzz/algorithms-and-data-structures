n, m = map(int, input().split())

a = [[0 for _ in range(n)] for _ in range(n)]

for _ in range(m):
    u, v = map(int, input().split())
    a[u-1][v-1] = 1
    a[v-1][u-1] = 1

flag = True

for i in range(n):
    for j in range(n):
        if i != j and a[i][j] == 0:
            flag = False

print('YES' if flag else 'NO')
