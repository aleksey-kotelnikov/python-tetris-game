"""Игровое поле (матрица)."""

from constants import BOARD_WIDTH, BOARD_HEIGHT, BLOCK_SIZE, BOARD_X, BOARD_Y, BLACK

class Board:
    def __init__(self):
        self.grid = [[None for _ in range(BOARD_WIDTH)] for _ in range(BOARD_HEIGHT)]

    def is_valid(self, figure, new_matrix=None, new_x=None, new_y=None):
        pass