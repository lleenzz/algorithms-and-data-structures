from collections import deque


def bfs(x, y):
    queue = deque([(x, y)])
    visited[x][y] = True

    while queue:
        x, y = queue.popleft()

        for dx, dy in moves:
            nx = x + dx
            ny = y + dy

            if 0 <= nx < n and 0 <= ny < m:
                if a[nx][ny] == '#' and not visited[nx][ny]:
                    visited[nx][ny] = True
                    queue.append((nx, ny))


n, m = map(int, input().split())

a = [input() for _ in range(n)]

moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]

visited = [[False] * m for _ in range(n)]

count = 0

for i in range(n):
    for j in range(m):
        if a[i][j] == '#' and not visited[i][j]:
            bfs(i, j)
            count += 1

print(count)