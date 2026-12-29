"""Класс фигуры тетриса."""

import random
from constants import FIGURES, BOMB_COLOR, BOARD_WIDTH, THEMES

class Figure:
    def __init__(self, is_bomb=False, theme_key="classic"):
        self.is_bomb = is_bomb
        self.theme_key = theme_key
        
        if is_bomb:
            self.type = 'BOMB'
            self.matrix = [[1]]
            self.color = BOMB_COLOR
        else:
            self.type = random.choice(list(FIGURES.keys()))
            self.matrix = [row[:] for row in FIGURES[self.type]]
            self.color = THEMES[theme_key]["colors"][self.type]
        
        self.x = BOARD_WIDTH // 2 - len(self.matrix[0]) // 2
        self.y = -1

    def rotate(self):
        """Вращает фигуру по часовой стрелке."""
        n = len(self.matrix)
        rotated = [[self.matrix[n - 1 - j][i] for j in range(n)] for i in range(n)]
        return rotated

    def get_rotated(self):
        """Возвращает повернутую матрицу."""
        return self.rotate()