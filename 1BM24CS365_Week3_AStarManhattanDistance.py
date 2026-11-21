
import heapq

# Calculate Manhattan distance
def heuristic(state, goal):
    distance = 0

    for i in range(9):
        tile = state[i]

        if tile != 0:
            x1, y1 = divmod(i, 3)

            j = goal.index(tile)
            x2, y2 = divmod(j, 3)

            distance += abs(x1 - x2) + abs(y1 - y2)

    return distance


# Generate neighboring states
def get_neighbors(state):
    neighbors = []

    zero = state.index(0)
    x, y = divmod(zero, 3)

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dx, dy in moves:
        nx, ny = x + dx, y + dy

        if 0 <= nx < 3 and 0 <= ny < 3:
            new_pos = nx * 3 + ny

            next_state = list(state)

            next_state[zero], next_state[new_pos] = (
                next_state[new_pos], next_state[zero]
            )

            neighbors.append(tuple(next_state))

    return neighbors


# Reconstruct solution path
def reconstruct_path(parent, current):
    path = [current]

    while current in parent:
        current = parent[current]
        path.append(current)

    path.reverse()
    return path


# A* Search
def a_star(initial, goal):

    initial = tuple(initial)
    goal = tuple(goal)

    open_list = []
    g_score = {initial: 0}
    parent = {}

    h = heuristic(initial, goal)
    heapq.heappush(open_list, (h, 0, initial))

    while open_list:

        f, g, current = heapq.heappop(open_list)

        if g > g_score[current]:
            continue

        if current == goal:
            return reconstruct_path(parent, current)

        for next_state in get_neighbors(current):

            tentative_g = g + 1

            if (next_state not in g_score or
                tentative_g < g_score[next_state]):

                g_score[next_state] = tentative_g
                parent[next_state] = current

                h = heuristic(next_state, goal)
                f = tentative_g + h

                heapq.heappush(
                    open_list, (f, tentative_g, next_state)
                )

    return None


# Print solution
def print_path(path):
    if path is None:
        print("Solution not found")
        return

    print("Number of moves:", len(path) - 1)

    for state in path:
        for i in range(0, 9, 3):
            print(list(state[i:i+3]))
        print()


initial = [
    1, 2, 3,
    4, 0, 6,
    7, 5, 8
]

goal = [
    1, 2, 3,
    4, 5, 6,
    7, 8, 0
]

path = a_star(initial, goal)
print_path(path)
