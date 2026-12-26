"""Отрисовка интерфейса игры."""

import pygame as pg
import random
from constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT, BOARD_WIDTH, BOARD_HEIGHT,
    BLOCK_SIZE, BOARD_X, BOARD_Y, BLACK, WHITE, GRAY,
    NEXT_X, NEXT_Y, NEXT_BOX_SIZE,
    DIFFICULTY_EASY, DIFFICULTY_NORMAL, DIFFICULTY_HARD,
    GRID_COLOR,
    PARTICLE_COUNT, PARTICLE_COLOR, PARTICLE_SPEED_MIN, PARTICLE_SPEED_MAX
)

def show_start_screen(screen, font):
    """Отображает меню выбора сложности.
    
    Returns:
        int: Значение FALL_SPEED для выбранной сложности.
    """
    title_font = pg.font.SysFont('arial', 80, bold=True)
    text_font = pg.font.SysFont('arial', 36)
    
    while True:
        screen.fill(BLACK)
        
        title = title_font.render("TETRIS", True, WHITE)
        screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4)))
        
        inst = text_font.render("Choose difficulty by pressing 1, 2 or 3", True, GRAY)
        screen.blit(inst, inst.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 60)))
        
        easy = text_font.render("1 - EASY", True, (0, 255, 0))
        normal = text_font.render("2 - NORMAL", True, (255, 255, 0))
        hard = text_font.render("3 - HARD", True, (255, 50, 50))
        
        screen.blit(easy, easy.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20)))
        screen.blit(normal, normal.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 70)))
        screen.blit(hard, hard.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 120)))
        
        pg.display.update()
        
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                raise SystemExit
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_1:
                    return DIFFICULTY_EASY
                if event.key == pg.K_2:
                    return DIFFICULTY_NORMAL
                if event.key == pg.K_3:
                    return DIFFICULTY_HARD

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

def shake_screen(screen, intensity=8, duration=10):
    """Создает эффект тряски экрана при взрыве бомбы."""
    for _ in range(duration):
        dx = random.randint(-intensity, intensity)
        dy = random.randint(-intensity, intensity)
        
        snapshot = screen.copy()
        screen.fill((0, 0, 0))
        screen.blit(snapshot, (dx, dy))
        pg.display.update()
        pg.time.wait(15)

def create_background_particles():
    """Создает список фоновых частиц (звёзд)."""
    particles = []
    for _ in range(PARTICLE_COUNT):
        x = random.randint(0, SCREEN_WIDTH)
        y = random.randint(0, SCREEN_HEIGHT)
        speed = random.uniform(PARTICLE_SPEED_MIN, PARTICLE_SPEED_MAX)
        particles.append([x, y, speed])
    return particles

def update_and_draw_particles(screen, particles):
    """Обновляет позиции частиц и рисует их."""
    for p in particles:
        p[1] += p[2]
        if p[1] > SCREEN_HEIGHT:
            p[1] = 0
            p[0] = random.randint(0, SCREEN_WIDTH)
        pg.draw.circle(screen, PARTICLE_COLOR, (int(p[0]), int(p[1])), 1)