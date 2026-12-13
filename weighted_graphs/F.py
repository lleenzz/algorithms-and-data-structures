def floyd(graph, N):
    dist = [[float('inf')] * N for _ in range(N)]

    for i in range(N):
        for j in range(N):
            if graph[i][j] != -1:
                dist[i][j] = graph[i][j]


    for k in range(N):
        for i in range(N):
            for j in range(N):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    return dist

n, s, t = map(int, input().split())

graph = []
for i in range(n):
    graph.append(list(map(int, input().split())))

s -= 1
t -= 1

dist = floyd(graph, n)

if dist[s][t] == float('inf'):
    print(-1)
else:
    print(dist[s][t])