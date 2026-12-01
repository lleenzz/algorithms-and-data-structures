from collections import deque


def bfs(x, y):
    queue = deque([(x, y)])
    distance[x][y] = 0

    while queue:
        x, y = queue.popleft()

        if (x, y) == (x2, y2):
            return

        for dx, dy in moves:
            nx = x + dx
            ny = y + dy

            if 1 <= nx <= n and 1 <= ny <= n:
                if distance[nx][ny] == -1:
                    distance[nx][ny] = distance[x][y] + 1
                    parent[nx][ny] = (x, y)
                    queue.append((nx, ny))


n = int(input())
x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())

moves = [
    (2, 1), (2, -1),
    (-2, 1), (-2, -1),
    (1, 2), (1, -2),
    (-1, 2), (-1, -2)
]

distance = [[-1] * (n + 1) for _ in range(n + 1)]
parent = [[-1] * (n + 1) for _ in range(n + 1)]

bfs(x1, y1)

print(distance[x2][y2])

route = []
current = (x2, y2)

while current != -1:
    route.append(current)
    x, y = current
    current = parent[x][y]

route.reverse()

for x, y in route:
    print(x, y)