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

n, m = map(int, input().split())

graph = [[-1] * n for _ in range(n)]

for i in range(n):
    graph[i][i] = 0
for i in range(m):
    a, b, w = map(int, input().split())
    a -= 1
    b -= 1
    graph[a][b] = w
    graph[b][a] = w

dist = floyd(graph, n)

minimum = float('inf')
stol = 0

for i in range(n):
    maximum = 0

    for j in range(n):
        if dist[i][j] > maximum:
            maximum = dist[i][j]

    if maximum < minimum:
        minimum = maximum
        stol = i

print(stol + 1)
