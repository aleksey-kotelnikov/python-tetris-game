"""Отрисовка интерфейса игры."""

import pygame as pg
from constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT, BOARD_WIDTH, BOARD_HEIGHT,
    BLOCK_SIZE, BOARD_X, BOARD_Y, BLACK, WHITE, GRAY
)

def draw_board_border(screen):
    """Рисует рамку вокруг игрового поля."""
    pg.draw.rect(screen, GRAY, (BOARD_X - 2, BOARD_Y - 2, BOARD_WIDTH * BLOCK_SIZE + 4, BOARD_HEIGHT * BLOCK_SIZE + 4), 3)

def draw_figure(screen, figure):
    """Отрисовывает падающую фигуру."""
    for row_i, row in enumerate(figure.matrix):
        for col_i, val in enumerate(row):
            if val:
                gx = BOARD_X + (figure.x + col_i) * BLOCK_SIZE
                gy = BOARD_Y + (figure.y + row_i) * BLOCK_SIZE
                if gy >= 0:
                    pg.draw.rect(screen, figure.color, (gx, gy, BLOCK_SIZE, BLOCK_SIZE))
                    pg.draw.rect(screen, (30, 30, 30), (gx, gy, BLOCK_SIZE, BLOCK_SIZE), 1)

def draw_score(screen, score, level, font):
    """Отрисовывает счет и уровень."""
    score_text = font.render(f"Score: {score}", True, WHITE)
    level_text = font.render(f"Level: {level}", True, WHITE)
    screen.blit(score_text, (BOARD_X + BOARD_WIDTH * BLOCK_SIZE + 20, 60))
    screen.blit(level_text, (BOARD_X + BOARD_WIDTH * BLOCK_SIZE + 20, 100))