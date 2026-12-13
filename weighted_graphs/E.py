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

        for b, a_t, b_t in graph[min_index]:
            if dist[min_index] <= a_t:
                if b_t < dist[b]:
                    dist[b] = b_t
    return dist[end] if dist[end] != float('inf') else -1

n = int(input())
d, v = map(int, input().split())
r = int(input())

d -= 1
v -= 1

graph = [[] for _ in range(n)]

for _ in range(r):
    a, a_t, b, b_t = map(int, input().split())
    a -= 1
    b -= 1

    graph[a].append((b, a_t, b_t))

print(dijkstra(graph, d, v))