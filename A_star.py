import heapq

# Input start and goal states
start = tuple(tuple(input().split()) for _ in range(3))
goal  = tuple(tuple(input().split()) for _ in range(3))

# Heuristic function (Misplaced Tiles)
h = lambda s: sum(
    s[i][j] != goal[i][j] and s[i][j] != 'X'
    for i in range(3)
    for j in range(3)
)

# Find blank position
def blank(s):
    for i in range(3):
        for j in range(3):
            if s[i][j] == 'X':
                return i, j

# Generate neighbors
def neighbors(s):
    x, y = blank(s)
    moves = [(x-1,y), (x+1,y), (x,y-1), (x,y+1)]
    res = []

    for nx, ny in moves:
        if 0 <= nx < 3 and 0 <= ny < 3:
            t = [list(r) for r in s]
            t[x][y], t[nx][ny] = t[nx][ny], t[x][y]
            res.append(tuple(tuple(r) for r in t))

    return res

# Display state
def show(s):
    for r in s:
        print(" ".join(r))
    print()

# A* algorithm
def astar():
    pq = [(h(start), 0, start)]  # (f, g, state)
    visited = set()
    parent = {start: None}

    while pq:
        f, g, s = heapq.heappop(pq)

        # Goal check
        if s == goal:
            print("Solved with cost:", g)

            path = []
            while s:
                path.append(s)
                s = parent[s]

            path.reverse()

            print("\nSteps:\n")
            for step in path:
                show(step)

            return

        if s in visited:
            continue

        visited.add(s)

        for n in neighbors(s):
            if n not in parent:
                parent[n] = s
                heapq.heappush(pq, (g + 1 + h(n), g + 1, n))

    print("No solution")

# Run
astar()