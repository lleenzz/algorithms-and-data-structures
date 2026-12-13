def floyd(graph, N):
    dist = [[float('inf')] * N for _ in range(N)]

    for i in range(N):
        for j in range(N):
            dist[i][j] = graph[i][j]

    for k in range(N):
        for i in range(N):
            for j in range(N):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    return dist


n = int(input())

graph = []
for i in range(n):
    graph.append(list(map(int, input().split())))

dist = floyd(graph, n)

minimum = float('inf')

for i in range(n):
    if dist[i][i] < 0:
        print(-1)
        exit()

    for j in range(n):
        if i != j:
            minimum = min(minimum, dist[i][j])

print(minimum)