# test_project.py
from project import available_moves, apply_move, check_winner, ai_best_move


def test_available_moves_empty():
    b = [None] * 9
    assert available_moves(b) == [0, 1, 2, 3, 4, 5, 6, 7, 8]


def test_available_moves_partial():
    b = ["X", None, "O", None, "X", None, None, None, "O"]
    assert available_moves(b) == [1, 3, 5, 6, 7]


def test_apply_move_ok_and_immutable():
    b = [None] * 9
    b2 = apply_move(b, 5, "X")
    assert b2[4] == "X"
    assert b[4] is None


def test_apply_move_invalid_position():
    import pytest

    b = [None] * 9
    with pytest.raises(ValueError):
        apply_move(b, 0, "X")
    with pytest.raises(ValueError):
        apply_move(b, 10, "X")


def test_apply_move_occupied_cell():
    import pytest

    b = [None] * 9
    b = apply_move(b, 1, "X")
    with pytest.raises(ValueError):
        apply_move(b, 1, "O")


def test_apply_move_bad_player_symbol():
    import pytest

    b = [None] * 9
    with pytest.raises(ValueError):
        apply_move(b, 1, "A")


def test_check_winner_row_col_diag_and_none():
    # row win
    b = ["X", "X", "X", None, None, None, None, None, None]
    assert check_winner(b) == "X"
    # column win
    b = ["O", None, None, "O", None, None, "O", None, None]
    assert check_winner(b) == "O"
    # diagonal win
    b = ["X", None, None, None, "X", None, None, None, "X"]
    assert check_winner(b) == "X"
    # no winner
    b = [None] * 9
    assert check_winner(b) is None


def test_ai_takes_winning_move():
    # O to play; O can win at idx 2
    b = ["O", "O", None, None, "X", None, None, None, "X"]
    assert ai_best_move(b, ai="O", human="X") == 2


def test_ai_blocks_opponent():
    # X threatens diag (0,4,8); O must block idx 8
    b = ["X", None, "O", None, "X", None, None, None, None]
    assert ai_best_move(b, ai="O", human="X") == 8

def test_ai_best_move():
    b = ["O", "O", None, None, "X", None, None, None, "X"]
    assert ai_best_move(b, ai="O", human="X") == 2