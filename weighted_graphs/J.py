import heapq

def dijkstra(graph, start, end):
    n = len(graph)
    dist = [float('inf')] * n
    dist[start] = 0

    pq = [(0, start)]

    while pq:
        cur_dist, cur_vertex = heapq.heappop(pq)

        if cur_vertex == end:
            break

        if dist[cur_vertex] < cur_dist:
            continue

        for neighbor, weight in graph[cur_vertex].items():
            d = cur_dist + weight

            if d < dist[neighbor]:
                dist[neighbor] = d
                heapq.heappush(pq, (d, neighbor))

    return dist[end] if dist[end] != float('inf') else -1


n, m = map(int, input().split())

graph = {i: {} for i in range(n)}

for _ in range(m):
    a, b, w = map(int, input().split())
    a -= 1
    b -= 1

    if b not in graph[a] or w < graph[a][b]:
        graph[a][b] = w
        graph[b][a] = w

a, b = map(int, input().split())

a -= 1
b -= 1

print(dijkstra(graph, a, b))