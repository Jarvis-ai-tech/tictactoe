import tictactoe

def print_board(board):
    for row in board:
        print([" " if cell is None else cell for cell in row])
    print()


if __name__ == "__main__":
    board = tictactoe.initial_state()

    while not tictactoe.terminal(board):
        print_board(board)
        current = tictactoe.player(board)
        print(f"{current}'s turn")

        if current == tictactoe.X:
            # Human input
            try:
                i, j = map(int, input("Enter row and column (0 1): ").split())
                if (i, j) not in tictactoe.actions(board):
                    raise ValueError
                board = tictactoe.result(board, (i, j))
            except:
                print("Invalid move. Try again.")
        else:
            print("AI is thinking...")
            move = tictactoe.minimax(board)
            board = tictactoe.result(board, move)

    print_board(board)
    win = tictactoe.winner(board)
    if win:
        print(f"{win} wins!")
    else:
        print("It's a draw!")
