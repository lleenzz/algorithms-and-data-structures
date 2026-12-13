def floyd(graph, N):
    dist = [[0] * N for _ in range(N)]

    for i in range(N):
        for j in range(N):
            dist[i][j] = graph[i][j]

    for k in range(N):
        for i in range(N):
            for j in range(N):
                if dist[i][k] == 1 and dist[k][j] == 1:
                    dist[i][j] = 1

    return dist


n = int(input())

graph = []
for i in range(n):
    graph.append(list(map(int, input().split())))

dist = floyd(graph, n)

for row in dist:
    print(*row)