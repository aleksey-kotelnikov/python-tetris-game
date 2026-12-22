"""Отрисовка интерфейса игры."""

import pygame as pg
from constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT, BOARD_WIDTH, BOARD_HEIGHT,
    BLOCK_SIZE, BOARD_X, BOARD_Y, BLACK, WHITE, GRAY,
    NEXT_X, NEXT_Y, NEXT_BOX_SIZE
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

def draw_ghost(screen, figure, board):
    """Отрисовывает тень (ghost piece) в месте падения фигуры."""
    ghost_y = figure.y
    while board.is_valid(figure, new_y=ghost_y + 1):
        ghost_y += 1
        
    for row_i, row in enumerate(figure.matrix):
        for col_i, val in enumerate(row):
            if val:
                gx = BOARD_X + (figure.x + col_i) * BLOCK_SIZE
                gy = BOARD_Y + (ghost_y + row_i) * BLOCK_SIZE
                if gy >= 0:
                    ghost_surf = pg.Surface((BLOCK_SIZE, BLOCK_SIZE), pg.SRCALPHA)
                    ghost_surf.fill((*figure.color, 60))
                    screen.blit(ghost_surf, (gx, gy))
                    pg.draw.rect(screen, figure.color, (gx, gy, BLOCK_SIZE, BLOCK_SIZE), 1)

def draw_score(screen, score, level, font):
    """Отрисовывает счет и уровень."""
    score_text = font.render(f"Score: {score}", True, WHITE)
    level_text = font.render(f"Level: {level}", True, WHITE)
    screen.blit(score_text, (BOARD_X + BOARD_WIDTH * BLOCK_SIZE + 20, 60))
    screen.blit(level_text, (BOARD_X + BOARD_WIDTH * BLOCK_SIZE + 20, 100))

def draw_next_figure(screen, figure, font):
    """Отрисовывает следующую фигуру в отдельной области."""
    pg.draw.rect(screen, GRAY, (NEXT_X, NEXT_Y, NEXT_BOX_SIZE, NEXT_BOX_SIZE), 2)
    label = font.render("NEXT", True, WHITE)
    screen.blit(label, (NEXT_X, NEXT_Y - 30))
    
    if figure is None:
        return
    
    matrix = figure.matrix
    fig_w = len(matrix[0]) * BLOCK_SIZE
    fig_h = len(matrix) * BLOCK_SIZE
    offset_x = NEXT_X + (NEXT_BOX_SIZE - fig_w) // 2
    offset_y = NEXT_Y + (NEXT_BOX_SIZE - fig_h) // 2
    
    for row_i, row in enumerate(matrix):
        for col_i, val in enumerate(row):
            if val:
                gx = offset_x + col_i * BLOCK_SIZE
                gy = offset_y + row_i * BLOCK_SIZE
                pg.draw.rect(screen, figure.color, (gx, gy, BLOCK_SIZE, BLOCK_SIZE))
                pg.draw.rect(screen, (30, 30, 30), (gx, gy, BLOCK_SIZE, BLOCK_SIZE), 1)