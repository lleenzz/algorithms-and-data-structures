def dfs(start):
    global cycle
    color[start] = 'g'
    for i in graph[start]:
        if color[i] == 'w':
            dfs(i)
        if color[i] == 'g':
            cycle = True
    color[start] = 'b'

n = int(input())
a = []

for i in range(n):
    row = list(map(int, input().split()))
    a.append(row)

graph = [[] for _ in range(n)]

for i in range(n):
    for j in range(n):
        if a[i][j] == 1:
            graph[i].append(j)


color = ['w'] * n
cycle = False

for i in range(n):
    if color[i] == 'w':
        dfs(i)

print(1 if cycle else 0)
