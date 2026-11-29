def dfs(v):
    visited[v] = True

    for u in graph[v]:
        if not visited[u]:
            print(v, u)
            dfs(u)


n, m = map(int, input().split())

graph = [[] for _ in range(n + 1)]

for _ in range(m):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

visited = [False] * (n + 1)

dfs(1)