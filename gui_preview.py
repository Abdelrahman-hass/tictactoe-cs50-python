import tkinter as tk
from tkinter import messagebox
from project import check_winner, available_moves, ai_best_move, ai_easy_move

WIN_TRIPLES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
)


def center_window(root, w=360, h=520):
    root.update_idletasks()
    sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
    x, y = (sw - w) // 2, (sh - h) // 2
    root.geometry(f"{w}x{h}+{x}+{y}")


def main():
    root = tk.Tk()
    root.title("Tic Tac Toe")
    center_window(root, 360, 520)
    root.resizable(False, False)

    # --- game state ---
    board = [None] * 9
    current_player = "X"
    busy = False

    # Tk control vars (UI ↔ code)
    ai_mode = tk.BooleanVar(value=True)     # Play vs AI (O)
    difficulty = tk.StringVar(value="hard") # 'easy' or 'hard'
    first_turn = tk.StringVar(value="X")    # 'X' or 'O'

    # --- UI: status + board frame ---
    status = tk.Label(root, text="Player X's turn", font=("Helvetica", 12))
    status.pack(pady=(8, 0))

    board_frame = tk.Frame(root, padx=10, pady=10)
    board_frame.pack()
    for i in range(3):
        board_frame.grid_rowconfigure(i, weight=1)
        board_frame.grid_columnconfigure(i, weight=1)

    buttons = []

    # ---------- helpers ----------
    def winning_line():
        for a, b, c in WIN_TRIPLES:
            if board[a] and board[a] == board[b] == board[c]:
                return (a, b, c)
        return None

    def set_buttons_state(state="normal"):
        for btn in buttons:
            btn.config(state=state)

    def clear_buttons():
        for btn in buttons:
            btn.config(text="", bg="SystemButtonFace", activebackground="SystemButtonFace", state="normal")

    def finish(result: str):
        if result in ("X", "O"):
            status.config(text=f"{result} wins!")
            line = winning_line()
            if line:
                for i in line:
                    buttons[i].config(bg="#9CFFB8", activebackground="#9CFFB8")
            messagebox.showinfo("Game Over", f"Player {result} wins!")
        else:
            status.config(text="It's a draw.")
            messagebox.showinfo("Game Over", "It's a draw.")
        set_buttons_state("disabled")

    def reset():
        nonlocal board, current_player, busy
        board = [None] * 9
        current_player = "X" if first_turn.get() == "X" else "O"
        busy = False
        clear_buttons()
        if ai_mode.get() and current_player == "O":
            status.config(text="AI is thinking…")
            root.after(200, ai_move)
        else:
            status.config(text=f"Player {current_player}'s turn")

    # ---------- game flow ----------
    def on_cell_click(idx: int):
        nonlocal current_player, busy
        if busy or board[idx] is not None:
            return

        board[idx] = current_player
        buttons[idx].config(text=current_player)

        w = check_winner(board)
        if w:
            finish(w); return
        if not available_moves(board):
            finish("draw"); return

        current_player = "O" if current_player == "X" else "X"
        status.config(text=f"Player {current_player}'s turn")

        if ai_mode.get() and current_player == "O":
            busy = True
            status.config(text="AI is thinking…")
            root.after(180, ai_move)

    def ai_move():
        nonlocal busy, current_player
        idx = ai_best_move(board, ai="O", human="X") if difficulty.get() == "hard" else ai_easy_move(board)
        if idx is None:
            finish("draw"); busy = False; return

        board[idx] = "O"
        buttons[idx].config(text="O")

        w = check_winner(board)
        if w:
            finish(w); busy = False; return
        if not available_moves(board):
            finish("draw"); busy = False; return

        current_player = "X"
        status.config(text="Player X's turn")
        busy = False

    # --- build 3x3 buttons ---
    for i in range(9):
        btn = tk.Button(
            board_frame, text="", width=5, height=2, font=("Helvetica", 20),
            command=(lambda idx=i: on_cell_click(idx))
        )
        btn.grid(row=i // 3, column=i % 3, padx=5, pady=5, sticky="nsew")
        buttons.append(btn)

    # --- Controls: AI toggle, difficulty, first turn, reset ---
    controls = tk.Frame(root)
    controls.pack(pady=(0, 10))

    tk.Checkbutton(controls, text="Play vs AI (O)", variable=ai_mode).grid(row=0, column=0, padx=6, pady=4, sticky="w")

    tk.Label(controls, text="Difficulty:").grid(row=0, column=1, padx=(10, 0), sticky="e")
    tk.Radiobutton(controls, text="Easy", variable=difficulty, value="easy").grid(row=0, column=2, padx=4, sticky="w")
    tk.Radiobutton(controls, text="Hard", variable=difficulty, value="hard").grid(row=0, column=3, padx=4, sticky="w")

    tk.Label(controls, text="First:").grid(row=1, column=1, padx=(10, 0), pady=4, sticky="e")
    tk.Radiobutton(controls, text="X", variable=first_turn, value="X").grid(row=1, column=2, padx=4, sticky="w")
    tk.Radiobutton(controls, text="AI (O)", variable=first_turn, value="O").grid(row=1, column=3, padx=4, sticky="w")

    tk.Button(controls, text="Reset", font=("Helvetica", 12), command=reset).grid(row=1, column=0, padx=6, pady=4, sticky="w")

    # start initial game respecting settings
    reset()
    root.mainloop()


if __name__ == "__main__":
    main()
