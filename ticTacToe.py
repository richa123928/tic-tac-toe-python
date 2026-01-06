# Simple two-player Tic-Tac-Toe (3x3) — console version

def create_board():
    return [[" " for _ in range(3)] for _ in range(3)]

def print_board(board):
    print()
    for r in range(3):
        print(" " + " | ".join(board[r]))
        if r < 2:
            print("---+---+---")
    print()

def is_valid_move(board, row, col):
    return 0 <= row < 3 and 0 <= col < 3 and board[row][col] == " "

def has_winner(board):
    # rows
    for r in range(3):
        if board[r][0] != " " and board[r][0] == board[r][1] == board[r][2]:
            return board[r][0]
    # cols
    for c in range(3):
        if board[0][c] != " " and board[0][c] == board[1][c] == board[2][c]:
            return board[0][c]
    # diagonals
    if board[0][0] != " " and board[0][0] == board[1][1] == board[2][2]:
        return board[0][0]
    if board[0][2] != " " and board[0][2] == board[1][1] == board[2][0]:
        return board[0][2]
    return None

def is_draw(board):
    for r in range(3):
        for c in range(3):
            if board[r][c] == " ":
                return False
    return has_winner(board) is None

def get_move(player):
    # input format: row col  (1-indexed)
    while True:
        try:
            move = input(f"Player {player} — enter your move as 'row col' (1-3 each): ").strip()
            parts = move.split()
            if len(parts) != 2:
                raise ValueError
            row, col = int(parts[0]) - 1, int(parts[1]) - 1
            if not (0 <= row < 3 and 0 <= col < 3):
                print("Row and column must be between 1 and 3. Try again.")
                continue
            return row, col
        except ValueError:
            print("Invalid input. Example of valid input: 2 3  (row 2, column 3). Try again.")

def play_game():
    board = create_board()
    current = "X"   # X always starts
    print("Welcome to Tic-Tac-Toe! Players: X and O")
    print("Board positions are rows and columns numbered 1 to 3.")
    print_board(board)

    while True:
        row, col = get_move(current)
        if not is_valid_move(board, row, col):
            print("That cell is already taken. Choose another one.")
            continue

        board[row][col] = current
        print_board(board)

        winner = has_winner(board)
        if winner:
            print(f"Player {winner} wins! 🎉")
            break

        if is_draw(board):
            print("It's a draw! ♟️")
            break

        # swap player
        current = "O" if current == "X" else "X"

if __name__ == "__main__":
    play_game()

