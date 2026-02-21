import time
from namespace import (
    BLACK,
    BOOL_COLOR,
)

from create_pattern import create_pattern
from board_drawer import get_start_position
from pattern_recognizer import pattern_recognizer


def game(rule, board_size, nrows, row_delay, alignment):
    rule_binary = create_pattern(rule)
    start_position = get_start_position(board_size, alignment=alignment)
    board_lenght = len(start_position)

    board = [start_position]
    i = 0

    print(start_position)
    for i in range(nrows):
        new_row = ""
        for j in range(board_lenght):
            if j == 0:
                pattern = BLACK + board[i][j] + board[i][j + 1]
            elif j == board_lenght - 1:
                pattern = board[i][j - 1] + board[i][j] + BLACK
            else:
                pattern = board[i][j - 1] + board[i][j] + board[i][j + 1]

            new_value = rule_binary[pattern_recognizer(pattern)]
            new_row += BOOL_COLOR[new_value]
        board.append(new_row)

        print(new_row)
        time.sleep(row_delay)
