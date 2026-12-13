def dijkstra(graph, start, end):
    n = len(graph)
    visited = [False] * n
    dist = [float('inf')] * n
    dist[start] = 0

    for _ in range(n):
        min_dist = float('inf')
        min_index = -1

        for j in range(n):
            if not visited[j] and dist[j] < min_dist:
                min_dist = dist[j]
                min_index = j

        if min_index == -1:
            break

        visited[min_index] = True

        for i in range(n):
            if graph[min_index][i] >= 0:
                new_dist = dist[min_index] + graph[min_index][i]
                if new_dist < dist[i]:
                    dist[i] = new_dist

    return dist[end] if dist[end] != float('inf') else -1

n = int(input())
weight = list(map(int, input().split()))
M = int(input())

graph = [[-1] * n for _ in range(n)]

for i in range(M):
    a, b = map(int, input().split())
    a -= 1
    b -= 1

    graph[a][b] = weight[a]
    graph[b][a] = weight[b]

print(dijkstra(graph,0, n - 1))