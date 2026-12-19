"""Константы игры «Тетрис»."""

# Размеры
SCREEN_WIDTH = 500
SCREEN_HEIGHT = 700
BLOCK_SIZE = 35
BOARD_WIDTH = 10
BOARD_HEIGHT = 20
BOARD_X = (SCREEN_WIDTH - BOARD_WIDTH * BLOCK_SIZE) // 2
BOARD_Y = 50

# Цвета
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (50, 50, 50)
COLORS = {
    'I': (0, 255, 255),
    'O': (255, 255, 0),
    'T': (128, 0, 128),
    'S': (0, 255, 0),
    'Z': (255, 0, 0),
    'J': (0, 0, 255),
    'L': (255, 165, 0),
}