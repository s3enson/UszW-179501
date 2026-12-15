EMPTY = 0
WALL = -1
GOAL = 1
TRAP = 2
BATTERY = 3


def GRID77():
    rt = [
        [0, 0, 0, 0, 0, 0, 1],
        [0, 0, -1, 0, 2, 0, 0],
        [0, 0, -1, 0, 0, 0, 0],
        [0, 0, -1, 0, 0, 3, 0],
        [0, 0, 0, 3, 0, -1, 0],
        [0, 0, 0, 0, 0, -1, 0],
        [0, 0, 0, 0, 0, 0, 0],
    ]

    GRIDX, GRIDY = 7, 7

    START = (2, 0)
    TERMINAL = (0, 6)

    return GRIDX, GRIDY, START, TERMINAL, rt