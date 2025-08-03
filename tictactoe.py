import tkinter as tk
import random
from tkinter import messagebox

# Constants
EMPTY = ""
HUMAN = "X"
COMPUTER = "O"

class TicTacToeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe - Player vs Computer")
        self.board = [[EMPTY for _ in range(3)] for _ in range(3)]
        self.buttons = [[None for _ in range(3)] for _ in range(3)]

        self.status_label = tk.Label(root, text="Click Start to Begin", font=('Helvetica', 14))
        self.status_label.pack(pady=10)

        self.frame = tk.Frame(root)
        self.frame.pack()

        for i in range(3):
            for j in range(3):
                btn = tk.Button(self.frame, text="", font=('Helvetica', 24), width=5, height=2,
                                command=lambda row=i, col=j: self.make_move(row, col))
                btn.grid(row=i, column=j)
                self.buttons[i][j] = btn

        self.start_button = tk.Button(root, text="Start", font=('Helvetica', 12), command=self.start_game)
        self.start_button.pack(side=tk.LEFT, padx=20, pady=10)

        self.restart_button = tk.Button(root, text="Restart", font=('Helvetica', 12), command=self.restart_game)
        self.restart_button.pack(side=tk.RIGHT, padx=20, pady=10)

    def start_game(self):
        self.status_label.config(text="Your turn (X)")
        self.clear_board()

    def restart_game(self):
        self.clear_board()
        self.status_label.config(text="Game restarted! Your turn (X)")

    def clear_board(self):
        self.board = [[EMPTY for _ in range(3)] for _ in range(3)]
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(text="", state=tk.NORMAL)

    def make_move(self, row, col):
        if self.board[row][col] == EMPTY:
            self.board[row][col] = HUMAN
            self.buttons[row][col].config(text=HUMAN, state=tk.DISABLED)
            if self.check_winner(HUMAN):
                self.end_game("You win!")
                return
            elif self.is_draw():
                self.end_game("It's a draw!")
                return

            self.status_label.config(text="Computer's turn (O)")
            self.root.after(500, self.computer_move)

    def computer_move(self):
        empty_cells = [(i, j) for i in range(3) for j in range(3) if self.board[i][j] == EMPTY]
        if empty_cells:
            row, col = random.choice(empty_cells)
            self.board[row][col] = COMPUTER
            self.buttons[row][col].config(text=COMPUTER, state=tk.DISABLED)
            if self.check_winner(COMPUTER):
                self.end_game("Computer wins!")
            elif self.is_draw():
                self.end_game("It's a draw!")
            else:
                self.status_label.config(text="Your turn (X)")

    def check_winner(self, player):
        for i in range(3):
            if all(self.board[i][j] == player for j in range(3)) or \
               all(self.board[j][i] == player for j in range(3)):
                return True
        if all(self.board[i][i] == player for i in range(3)) or \
           all(self.board[i][2 - i] == player for i in range(3)):
            return True
        return False

    def is_draw(self):
        return all(self.board[i][j] != EMPTY for i in range(3) for j in range(3))

    def end_game(self, message):
        self.status_label.config(text=message)
        messagebox.showinfo("Game Over", message)
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeApp(root)
    root.mainloop()

