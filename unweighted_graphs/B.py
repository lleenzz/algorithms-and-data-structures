n = int(input())
a = []

for i in range(n):
    row = list(map(int, input().split()))
    a.append(row)


stok = []
count_stok = 0
for i in range(n):
    flag = True
    for j in range(n):
        if a[i][j] != 0:
            flag = False
    if flag:
        stok.append(i+1)
        count_stok += 1

istok = []
count_istok = 0
for i in range(n):
    flag = True
    for j in range(n):
        if a[j][i] != 0:
            flag = False
    if flag:
        istok.append(i+1)
        count_istok += 1

print(count_istok, *istok)
print(count_stok, *stok)
