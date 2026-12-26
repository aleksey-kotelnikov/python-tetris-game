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

# Фигуры (координаты относительно левого верхнего угла матрицы)
FIGURES = {
    'I': [[0, 0, 0, 0], [1, 1, 1, 1], [0, 0, 0, 0], [0, 0, 0, 0]],
    'O': [[1, 1], [1, 1]],
    'T': [[0, 1, 0], [1, 1, 1], [0, 0, 0]],
    'S': [[0, 1, 1], [1, 1, 0], [0, 0, 0]],
    'Z': [[1, 1, 0], [0, 1, 1], [0, 0, 0]],
    'J': [[1, 0, 0], [1, 1, 1], [0, 0, 0]],
    'L': [[0, 0, 1], [1, 1, 1], [0, 0, 0]],
}

FPS = 60
FALL_SPEED = 30  # Кадров на одну клетку

# Область для предпросмотра следующей фигуры
NEXT_X = BOARD_X + BOARD_WIDTH * BLOCK_SIZE + 20
NEXT_Y = 200
NEXT_BOX_SIZE = 4 * BLOCK_SIZE

# Цвет линий сетки
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (50, 50, 50)
GRID_COLOR = (25, 25, 25)

# Настройки сложности (скорость падения)
DIFFICULTY_EASY = 45
DIFFICULTY_NORMAL = 30
DIFFICULTY_HARD = 15

# Бомба
BOMB_COLOR = (255, 0, 0)
BOMB_RADIUS = 1
BOMB_CHANCE = 5

# Фоновые частицы
PARTICLE_COUNT = 50
PARTICLE_COLOR = (30, 30, 60)
PARTICLE_SPEED_MIN = 0.5
PARTICLE_SPEED_MAX = 2.0