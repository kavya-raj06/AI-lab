
def dls(state, goal, depth, limit, path):
    path.append(state)
    if state == goal:
        return True

    if depth == limit:
        path.pop()
        return False

    # Find the empty tile (0)
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                x, y = i, j

    # UP, DOWN, LEFT, RIGHT
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            next_state = [row[:] for row in state]
            next_state[x][y], next_state[nx][ny] = (
                next_state[nx][ny], next_state[x][y]
            )
            key = tuple(map(tuple, next_state))
            path_states = [tuple(map(tuple, s)) for s in path]
            if key not in path_states:
                if dls(next_state, goal, depth + 1, limit, path):
                    return True
    path.pop()
    return False


def ids(initial, goal, max_limit=50):
    limit = 0
    while limit <= max_limit:
        path = []
        if dls(initial, goal, 0, limit, path):
            return path
        limit += 1
    return None


initial = [
    [1, 2, 3],
    [4, 0, 6],
    [7, 5, 8]
]

goal = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]

path = ids(initial, goal)

if path:
    for state in path:
        for row in state:
            print(row)
        print()
else:
    print("Solution not found within depth limit")