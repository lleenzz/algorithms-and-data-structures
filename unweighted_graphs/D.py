def dfs(start):
    global count
    visited[start] = True
    count += 1
    for i in range(n):
        if a[start][i] == 1 and not visited[i]:
            dfs(i)

n, s = map(int, input().split())
a = []

for i in range(n):
    row = list(map(int, input().split()))
    a.append(row)

visited = [False] * n
s = s - 1
count = 0
dfs(s)

print(count)
