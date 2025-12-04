import math

PLAYER = "X"
AI = "O"
EMPTY = "_"

def print_board(board):
    for row in board:
        print(" ".join(row))
    print()

def check_winner(board):
    lines = (
        board[0], board[1], board[2],                        # rows
        [board[i][0] for i in range(3)],                    # col1
        [board[i][1] for i in range(3)],                    # col2
        [board[i][2] for i in range(3)],                    # col3
        [board[i][i] for i in range(3)],                    # diagonal
        [board[i][2-i] for i in range(3)]                   # anti diagonal
    )

    if [AI]*3 in lines: return AI
    if [PLAYER]*3 in lines: return PLAYER
    return None

def moves_left(board):
    return any(EMPTY in row for row in board)


def minimax(board, depth, isMax, maxDepth):
    winner = check_winner(board)
    if winner == AI:
        return 10 - depth
    if winner == PLAYER:
        return depth - 10
    if not moves_left(board) or depth == maxDepth:
        return 0

    if isMax:
        best = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == EMPTY:
                    board[i][j] = AI
                    best = max(best, minimax(board, depth+1, False, maxDepth))
                    board[i][j] = EMPTY
        return best
    else:
        best = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == EMPTY:
                    board[i][j] = PLAYER
                    best = min(best, minimax(board, depth+1, True, maxDepth))
                    board[i][j] = EMPTY
        return best


def best_move(board, maxDepth=5):
    bestScore = -math.inf
    move = (-1,-1)

    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                board[i][j] = AI
                score = minimax(board, 0, False, maxDepth)
                board[i][j] = EMPTY

                if score > bestScore:
                    bestScore = score
                    move = (i, j)

    return move


# Example:
board = [
    ["X", "O", "X"],
    ["_", "O", "_"],
    ["_", "_", "_"]
]

print("Current Board:")
print_board(board)

move = best_move(board)
print("AI should play at:", move)
