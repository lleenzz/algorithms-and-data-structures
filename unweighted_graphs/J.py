n, m = map(int, input().split())

edges = []

for _ in range(m):
    a, b = map(int, input().split())
    edges.append((a, b))

order = list(map(int, input().split()))

position = [0] * (n + 1)

for i in range(n):
    position[order[i]] = i

flag = True

for a, b in edges:
    if position[a] > position[b]:
        flag = False
        break

print('YES' if flag else 'NO')