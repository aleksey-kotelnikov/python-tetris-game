"""Игровое поле (матрица)."""

import pygame as pg
from constants import BOARD_WIDTH, BOARD_HEIGHT, BLOCK_SIZE, BOARD_X, BOARD_Y, GRID_COLOR, BOMB_RADIUS

class Board:
    def __init__(self):
        self.grid = [[None for _ in range(BOARD_WIDTH)] for _ in range(BOARD_HEIGHT)]

    def is_valid(self, figure, new_matrix=None, new_x=None, new_y=None):
        """Проверяет, можно ли поставить фигуру в указанные координаты."""
        matrix = new_matrix if new_matrix else figure.matrix
        x = new_x if new_x is not None else figure.x
        y = new_y if new_y is not None else figure.y

        for row_i, row in enumerate(matrix):
            for col_i, val in enumerate(row):
                if val:
                    gx = x + col_i
                    gy = y + row_i
                    if gx < 0 or gx >= BOARD_WIDTH or gy >= BOARD_HEIGHT:
                        return False
                    if gy >= 0 and self.grid[gy][gx] is not None:
                        return False
        return True

    def lock(self, figure):
        """Фиксирует фигуру на поле."""
        if figure.is_bomb:
            self.explode(figure.x, figure.y)
            return
        for row_i, row in enumerate(figure.matrix):
            for col_i, val in enumerate(row):
                if val:
                    gx = figure.x + col_i
                    gy = figure.y + row_i
                    if gy >= 0:
                        self.grid[gy][gx] = figure.color

    def explode(self, bx, by):
        """Взрывает блоки вокруг бомбы в радиусе BOMB_RADIUS."""
        for y in range(by - BOMB_RADIUS, by + BOMB_RADIUS + 1):
            for x in range(bx - BOMB_RADIUS, bx + BOMB_RADIUS + 1):
                if 0 <= y < BOARD_HEIGHT and 0 <= x < BOARD_WIDTH:
                    self.grid[y][x] = None

    def clear_lines(self):
        """Удаляет заполненные линии и возвращает их количество."""
        lines_cleared = 0
        new_grid = []
        for row in self.grid:
            if all(cell is not None for cell in row):
                lines_cleared += 1
            else:
                new_grid.append(row)
        while len(new_grid) < BOARD_HEIGHT:
            new_grid.insert(0, [None for _ in range(BOARD_WIDTH)])
        self.grid = new_grid
        return lines_cleared

    def draw(self, screen):
        """Отрисовывает сетку и поле."""
        for x in range(BOARD_WIDTH + 1):
            pg.draw.line(screen, GRID_COLOR, 
                         (BOARD_X + x * BLOCK_SIZE, BOARD_Y), 
                         (BOARD_X + x * BLOCK_SIZE, BOARD_Y + BOARD_HEIGHT * BLOCK_SIZE))
        for y in range(BOARD_HEIGHT + 1):
            pg.draw.line(screen, GRID_COLOR, 
                         (BOARD_X, BOARD_Y + y * BLOCK_SIZE), 
                         (BOARD_X + BOARD_WIDTH * BLOCK_SIZE, BOARD_Y + y * BLOCK_SIZE))

        for y, row in enumerate(self.grid):
            for x, color in enumerate(row):
                if color:
                    pg.draw.rect(
                        screen, color,
                        (BOARD_X + x * BLOCK_SIZE, BOARD_Y + y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
                    )
                    pg.draw.rect(
                        screen, (30, 30, 30),
                        (BOARD_X + x * BLOCK_SIZE, BOARD_Y + y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE), 1
                    )