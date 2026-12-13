import heapq

def dijkstra(graph, start):
    n = len(graph)
    dist = [2009000999] * n
    dist[start] = 0
    pq = [(0, start)]

    while pq:
        curr_dist, curr_node = heapq.heappop(pq)

        if dist[curr_node] < curr_dist:
            continue

        for neighbor, weight in graph[curr_node].items():
            d = curr_dist + weight
            if d < dist[neighbor]:
                dist[neighbor] = d
                heapq.heappush(pq, (d, neighbor))

    return dist


NUM = int(input())

for _ in range(NUM):
    n, m = map(int, input().split())

    graph = {i: {} for i in range(n)}

    for i in range(m):
        a, b, w = map(int, input().split())
        graph[a][b] = w
        graph[b][a] = w

    start = int(input())

    print(*dijkstra(graph, start))