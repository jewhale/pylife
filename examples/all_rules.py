import math
import time
from game import game

# %% Variables
board_size = 170
nrows = 87
row_delay = 0.02
alignment = "center"


# %% main
fill = "#" * (math.floor(board_size / 2) - 5)
for i in range(1, 255):
    print("\n")
    print("\n")
    print(f"{fill} RULE {i} {fill}")
    print("\n")
    print("\n")
    time.sleep(1.5)
    game(i, board_size, nrows, row_delay, alignment)
