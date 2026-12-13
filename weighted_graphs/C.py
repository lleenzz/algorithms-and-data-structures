def dijkstra(graph, start, end):
    n = len(graph)
    visited = [False] * n
    dist = [float('inf')] * n
    dist[start] = 0
    prev = [-1] * n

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
                    prev[i] = min_index

    if dist[end] == float('inf'):
        return [-1]
    else:
        path = []
        current = end

        while current != -1:
            path.append(current + 1)
            current = prev[current]

        path.reverse()
        return path



n, s, f = map(int, input().split())

graph = []
for i in range(n):
    graph.append(list(map(int, input().split())))

s -= 1
f -= 1

print(*dijkstra(graph, s, f))