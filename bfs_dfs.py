from collections import deque
graph = {
    'A': ['B', 'D', 'E'],
    'B': ['A', 'C', 'E'],
    'C': ['B', 'E', 'F', 'G'],
    'D': ['A', 'E'],
    'E': ['A', 'B', 'C', 'D', 'F'],
    'F': ['C', 'E', 'G'],
    'G': ['C', 'F']
}
def bfs(start):
    visited = []
    q = deque([start])
    while q:
        n = q.popleft()
        if n not in visited:
            visited.append(n)
            q += graph[n]
    return visited
def dfs(start, visited=[]):
    if start not in visited:
        visited.append(start)
        for n in graph[start]:
            dfs(n, visited)
    return visited
ch = input("1.BFS 2.DFS\nEnter Choice: ")
s = input("Start node: ").upper()
if ch == "1":
    print("BFS:", bfs(s))
else:
    print("DFS:", dfs(s, [])) 