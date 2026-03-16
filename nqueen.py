import time

N = 4

def print_board(board):
    for row in board:
        print(" ".join(row))
    print("\n")
    time.sleep(0.5)

def is_safe(board, row, col):

    for i in range(col):
        if board[row][i] == "Q":
            return False

    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == "Q":
            return False
        i -= 1
        j -= 1

    i, j = row, col
    while i < N and j >= 0:
        if board[i][j] == "Q":
            return False
        i += 1
        j -= 1

    return True


def solve(board, col):

    if col >= N:
        return True

    for i in range(N):

        if is_safe(board, i, col):

            board[i][col] = "Q"
            print("Menempatkan Queen di:", i, col)
            print_board(board)

            if solve(board, col + 1):
                return True

            board[i][col] = "."
            print("Backtracking dari:", i, col)
            print_board(board)

    return False


board = [["." for i in range(N)] for j in range(N)]

if solve(board, 0):
    print("Solusi ditemukan:")
    print_board(board)
else:
    print("Tidak ada solusi")