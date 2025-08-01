#Stephanie Heimbrecht, 7-21-25
#Lab 9 - unit tests for the fourInSequence code

from fourInSequence import (checkForNextMoveWin, checkAdjacent, checkDraw, checkWinner)

def test_checkfornextmovewin():
    board=[["X", "X", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", "."]]
    assert checkForNextMoveWin(board,'X')==True

def test_checkadjacent():
    board=[["X", "X", "O", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", "."]]
    assert checkAdjacent(board, 0,0,'X')==True

def test_checkdraw():
    board=[["X", "O", "X", "O", "X", "O", "X"],
            ["O", "X", "X", "O", "X", "X", "O"],
            ["X", "O", "O", "X", "O", "O", "X"],
            ["O", "X", "X", "O", "O", "X", "O"],
            ["X", "O", "O", "X", "X", "O", "X"],
            ["O", "X", "O", "X", "O", "X", "O"]]
    assert checkDraw(board)==True

def test_checkwinner():
    board=[["X", "X", "X", "X", "X", "X", "X"],
            [".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", "."]]
    assert checkWinner(board, 'X')==True