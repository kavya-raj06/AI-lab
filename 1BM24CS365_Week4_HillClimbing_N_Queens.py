import random

def heuristic(board):
    n = len(board)
    conflicts = 0

    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or \
               abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1

    return conflicts

def hill_climbing_search(n, board):
    while True:
        current_h = heuristic(board)
        if current_h == 0:
            return board

        best_board = board[:]
        best_h = current_h

        for col in range(n):
            for row in range(n):
                if row != board[col]:
                    neighbor = board[:]
                    neighbor[col] = row
                    h = heuristic(neighbor)

                    if h < best_h:
                        best_h = h
                        best_board = neighbor

        if best_h >= current_h:
            return None

        board = best_board

def hill_climbing_with_random_restart(n, initial_board=None):
    if initial_board is not None:
        board = list(initial_board)
    else:
        board = [random.randint(0, n - 1) for _ in range(n)]

    while True:
        solution = hill_climbing_search(n, board)
        if solution is not None:
            return solution
        board = [random.randint(0, n - 1) for _ in range(n)]

def display(board):
    if board is None:
        print("Solution not found")
        return

    for row in range(len(board)):
        print(" ".join(
            "Q" if board[col] == row else "."
            for col in range(len(board))
        ))

n = 4
initial_state = [3, 1, 2, 0]
print("Searching from initial state :", initial_state)
solution = hill_climbing_with_random_restart(n, initial_board=initial_state)
display(solution)