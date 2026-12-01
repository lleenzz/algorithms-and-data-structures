from collections import deque


def bfs(start):
    queue = deque([start])
    visited[start] = True
    distance[start] = 0

    while queue:
        v = queue.popleft()

        for u in range(n):
            if a[v][u] == 1 and not visited[u]:
                visited[u] = True
                queue.append(u)
                distance[u] = distance[v] + 1
                parent[u] = v


n = int(input())
a = []

for i in range(n):
    row = list(map(int, input().split()))
    a.append(row)

start, end = map(int, input().split())
start -= 1
end -= 1

visited = [False] * n
distance = [-1] * n
parent = [-1] * n

bfs(start)

if not visited[end]:
    print(-1)
elif start == end:
    print(0)
else:
    print(distance[end])

    route = []
    current = end

    while current != -1:
        route.append(current + 1)
        current = parent[current]

    print(*route[::-1])