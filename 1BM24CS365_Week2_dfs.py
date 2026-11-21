
def dfs(state, goal, visited, path):
    visited.add(tuple(map(tuple, state)))
    path.append(state)

    if state == goal:
        return True

    # Find zero(0)
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                x, y = i, j

    # UP, DOWN, LEFT, RIGHT
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for dx, dy in moves:
        nx, ny = x + dx, y + dy #next
        if 0 <= nx < 3 and 0 <= ny < 3:
            next_state = [row[:] for row in state]
            next_state[x][y], next_state[nx][ny] = (
                next_state[nx][ny], next_state[x][y]
            )
            key = tuple(map(tuple, next_state))
            if key not in visited:
                if dfs(next_state, goal, visited, path):
                    return True
    path.pop()
    return False


initial = [
    [8, 1, 3],
    [0, 2, 4],
    [7, 6, 5]
]

goal = [
    [1, 2, 3],
    [8, 0, 4],
    [7, 6, 5]
]

path = []
if dfs(initial, goal, set(), path):
    for state in path:
        for row in state:
            print(row)
        print()
else:
    print("Solution not found")