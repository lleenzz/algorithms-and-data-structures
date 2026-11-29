from collections import deque


def bfs(x, y):
    queue = deque([(x, y)])
    distance[x][y] = 0

    while queue:
        x, y = queue.popleft()

        for dx, dy in moves:
            nx = x + dx
            ny = y + dy

            if 0 <= nx < n and 0 <= ny < m:
                if a[nx][ny] == 0 and distance[nx][ny] == -1:
                    distance[nx][ny] = distance[x][y] + 1
                    queue.append((nx, ny))


n, m = map(int, input().split())

a = [list(map(int, input().split())) for _ in range(n)]

moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]

distance = [[-1] * m for _ in range(n)]

bfs(0, 0)

print(distance[n - 1][m - 1])