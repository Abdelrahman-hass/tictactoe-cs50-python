# Tic Tac Toe (CLI + GUI)

**Video Demo:** https://youtu.be/rfRNsY1Uw0M 
**Name:** Abdelrahman Mohamed Moustafa Mahmoud Hassanein
**GitHub Username:** Abdelrahman-hass  
**edX Username:** abdelrahman_3366  
**Location:** Jeddah, KSA  
**Recording Date:** 8 6 2025

---

## Summary

A fully-featured Tic Tac Toe implemented in Python with two front-ends:

- **CLI**: play Human vs Human or vs AI; includes a round-by-round **scoreboard**.
- **GUI (Tkinter)**: toggle **AI on/off**, **difficulty (Easy/Hard)**, choose **who goes first**, and **Reset**.

AI has two modes:
- **Easy** → random legal move  
- **Hard** → **unbeatable** Minimax search (win if possible, otherwise force a draw)

---

## Why I Built It

I wanted a compact project that demonstrates:
- Clear separation between **pure game logic** and **UI** (CLI / GUI).
- Use of **algorithms** (Minimax) in a small but complete setting.
- **Testing with `pytest`** for core rules and AI behaviors.
- Clean, readable code with straightforward error handling.

---

## Features

- **Two play styles**: Human vs Human, Human vs AI.
- **Two AI levels**: `easy` (random), `hard` (minimax).
- **CLI scoreboard** across consecutive rounds (tracks X, O, Draws).
- **GUI indicators**: shows whose turn it is; highlights the winning line; reset button.
- **Input validation**: positions 1–9, empty-square checks, and player symbol checks.
- **Deterministic AI** in Hard mode (no RNG), producing perfect play.

---

## How to Run

### Prerequisites
- **Python 3.10+** recommended.
- No third-party packages required.
- **Tkinter** is used for the GUI. If your Python lacks Tkinter:
  - **Debian/Ubuntu**: `sudo apt install python3-tk`
  - **Fedora**: `sudo dnf install python3-tkinter`
  - **Arch**: `sudo pacman -S tk`
  - **macOS**: Prefer the official Python.org installer (includes Tk). Homebrew users may need to ensure Tk support is present.
  - **Windows**: Tkinter is normally bundled with the standard Python installer.

### CLI
```bash
python project.py                # Human vs Human, X starts
python project.py --ai easy      # Human (X) vs Random AI (O)
python project.py --ai hard      # Human (X) vs Minimax AI (O)
python project.py --ai hard --first O  # AI starts as O


### GUI (Tkinter)
Run the GUI instead of the CLI:

- macOS/Linux:
  ```bash
  python3 project.py --gui
- macOS/Linux:
  ```bash
  python3 project.py --gui
  # or, depending on your setup:
  python project.py --gui
  ```