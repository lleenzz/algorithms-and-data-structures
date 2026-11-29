def dfs(start, parent):
    global cycle
    color[start] = 'g'
    for i in graph[start]:
        if i == parent:
            continue
        if color[i] == 'w':
            dfs(i, start)
        if color[i] == 'g':
            cycle = True
    color[start] = 'b'

n, m = map(int, input().split())
graph = {i: set() for i in range(1, n + 1)}

for i in range(m):
    a, b = map(int, input().split())
    graph[a].add(b)
    graph[b].add(a)


color = ['w'] * (n + 1)
cycle = False

dfs(1, -1)

print('NO' if cycle or 'w' in color[1:] else 'YES')
