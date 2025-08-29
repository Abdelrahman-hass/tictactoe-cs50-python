# project.py

# Flow:
# main() -> (GUI) gui_preview.main()
#       \-> (CLI) cli_loop() -> display_board/available_moves/apply_move/check_winner
#                          \-> ai_easy_move or ai_best_move -> _minimax

from __future__ import annotations
import argparse
import random


def display_board(board):
    """Return a human-friendly board string."""
    cells = [(board[i] if board[i] is not None else str(i + 1)) for i in range(9)]
    rows = [
        f" {cells[0]} | {cells[1]} | {cells[2]} ",
        "---+---+---",
        f" {cells[3]} | {cells[4]} | {cells[5]} ",
        "---+---+---",
        f" {cells[6]} | {cells[7]} | {cells[8]} ",
    ]
    return "\n".join(rows)


def available_moves(board):
    """Return a list of indexes (0..8) that are empty (None)."""
    return [i for i, v in enumerate(board) if v is None]


def apply_move(board, pos, player):
    """
    Apply a move:
        pos: 1..9 (human input)
        player: 'X' or 'O'
    Returns a NEW board. Raises ValueError on invalid input.
    """
    if player not in ("X", "O"):
        raise ValueError("player must be 'X' or 'O'")
    if not (1 <= pos <= 9):
        raise ValueError("position must be 1..9")

    idx = pos - 1
    if board[idx] is not None:
        raise ValueError("cell already occupied")

    new_board = board.copy()
    new_board[idx] = player
    return new_board


def check_winner(board):
    """Return 'X' or 'O' if someone won; otherwise None."""
    wins = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    ]
    for a, b, c in wins:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    return None


# ---------- AI (for CLI) ----------


def ai_best_move(board, ai="O", human="X"):
    """Unbeatable (minimax) move: return index 0..8 or None."""
    best_score = -10
    best_idx = None
    for idx in available_moves(board):
        board[idx] = ai
        score = _minimax(board, maximizing=False, ai=ai, human=human)
        board[idx] = None
        if score > best_score:
            best_score = score
            best_idx = idx
    return best_idx


def _minimax(board, maximizing, ai, human):
    w = check_winner(board)
    if w == ai:
        return 1
    if w == human:
        return -1
    if not available_moves(board):
        return 0

    if maximizing:
        best = -10
        for idx in available_moves(board):
            board[idx] = ai
            best = max(best, _minimax(board, False, ai, human))
            board[idx] = None
        return best
    else:
        best = 10
        for idx in available_moves(board):
            board[idx] = human
            best = min(best, _minimax(board, True, ai, human))
            board[idx] = None
        return best


def ai_easy_move(board):
    """Random legal move: return index 0..8 or None."""
    moves = available_moves(board)
    return random.choice(moves) if moves else None


# ---------- CLI game loop ----------


def cli_loop(ai_mode="none", first="X"):
    """
    ai_mode: 'none' (human vs human), 'easy' (random AI), 'hard' (minimax AI)
    first:   'X' or 'O' (X always human; O is AI when ai_mode!='none')
    """
    scores = {"X": 0, "O": 0, "D": 0}

    while True:
        print("\nTic Tac Toe — CLI")
        board = [None] * 9
        player = "X" if first == "X" else "O"

        while True:
            print()
            print(display_board(board))

            w = check_winner(board)
            if w:
                print(f"\n{w} wins!")
                scores[w] += 1
                break
            if not available_moves(board):
                print("\nIt's a draw!")
                scores["D"] += 1
                break

            # Human (X) turn
            if player == "X" or ai_mode == "none":
                raw = (
                    input(f"Player {player}, choose 1–9 (or q to quit): ")
                    .strip()
                    .lower()
                )
                if raw in {"q", "quit"}:
                    print("Goodbye!")
                    print_scoreboard(scores)
                    return
                if not raw.isdigit():
                    print("Please enter a number 1–9.")
                    continue
                pos = int(raw)
                try:
                    board = apply_move(board, pos, player)
                except Exception as e:
                    print(f"Invalid move: {e}")
                    continue
            else:
                # AI plays as O
                if ai_mode == "easy":
                    idx = ai_easy_move(board)
                else:
                    idx = ai_best_move(board, ai="O", human="X")
                board = apply_move(board, idx + 1, "O")
                print(f"\nAI played at position {idx + 1}")

            player = "O" if player == "X" else "X"

        print_scoreboard(scores)
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            break


def print_scoreboard(scores):
    print("\nScoreboard:")
    print(f"  X: {scores['X']}   O: {scores['O']}   Draws: {scores['D']}")


def main():
    parser = argparse.ArgumentParser(description="Tic Tac Toe (CLI or GUI)")
    parser.add_argument("--gui", action="store_true", help="Launch the Tkinter GUI")
    parser.add_argument(
        "--ai",
        choices=["none", "easy", "hard"],
        default="none",
        help="CLI: play vs AI (O). 'hard' is unbeatable.",
    )
    parser.add_argument(
        "--first", choices=["X", "O"], default="X", help="Who starts the CLI game"
    )
    args = parser.parse_args()

    if args.gui:
        from gui_preview import main as gui_main

        gui_main()
    else:
        cli_loop(ai_mode=args.ai, first=args.first)


if __name__ == "__main__":
    main()
