"""Главный файл игры «Тетрис»."""

import pygame as pg
import sys
import random
from constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT, BLACK, WHITE, FPS,
    BOARD_X, BOARD_Y, BOARD_WIDTH, BOARD_HEIGHT, BLOCK_SIZE, BOMB_CHANCE
)
from figures import Figure
from board import Board
from ui import (
    draw_board_border, draw_figure, draw_score, 
    draw_next_figure, draw_ghost, show_start_screen,
    create_background_particles, update_and_draw_particles
)

pg.init()
screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pg.display.set_caption("Tetris")
clock = pg.time.Clock()
font = pg.font.SysFont('arial', 24, bold=True)
pause_font = pg.font.SysFont('arial', 60, bold=True)
tetris_font = pg.font.SysFont('arial', 80, bold=True)

def create_figure():
    """Создает обычную фигуру или бомбу с вероятностью BOMB_CHANCE%."""
    if random.randint(1, 100) <= BOMB_CHANCE:
        return Figure(is_bomb=True)
    return Figure()

def try_rotate(figure, board):
    """Пытается повернуть фигуру с эффектом Wall Kick.
    
    Если поворот невозможен на месте, пробует сдвинуть фигуру 
    на 1-2 клетки влево/вправо или на 1 клетку вверх.
    
    Returns:
        bool: True, если поворот удался, иначе False.
    """
    rotated = figure.get_rotated()
    
    kicks = [
        (0, 0),   # обычный поворот
        (-1, 0),  # сдвиг влево
        (1, 0),   # сдвиг вправо
        (-2, 0),  # сдвиг на 2 влево
        (2, 0),   # сдвиг на 2 вправо
        (0, -1),  # сдвиг вверх
    ]
    
    for dx, dy in kicks:
        if board.is_valid(figure, new_matrix=rotated, new_x=figure.x + dx, new_y=figure.y + dy):
            figure.matrix = rotated
            figure.x += dx
            figure.y += dy
            return True
    return False

def main():
    fall_speed = show_start_screen(screen, font)
    
    board = Board()
    figure = create_figure()
    next_figure = create_figure()
    particles = create_background_particles()
    fall_timer = 0
    score = 0
    level = 1
    game_over = False
    is_paused = False
    is_clearing = False
    rotate_timer = 0
    rotate_offset = 0
    tetris_timer = 0

    while True:
        screen.fill(BLACK)
        update_and_draw_particles(screen, particles)

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_SPACE and not game_over:
                    is_paused = not is_paused
                
                if not game_over and not is_paused and not is_clearing:
                    if event.key == pg.K_LEFT:
                        if board.is_valid(figure, new_x=figure.x - 1):
                            figure.x -= 1
                    elif event.key == pg.K_RIGHT:
                        if board.is_valid(figure, new_x=figure.x + 1):
                            figure.x += 1
                    elif event.key == pg.K_DOWN:
                        if board.is_valid(figure, new_y=figure.y + 1):
                            figure.y += 1
                            score += 1
                    elif event.key == pg.K_UP:
                        if not figure.is_bomb:
                            if try_rotate(figure, board):
                                rotate_timer = 4

        if not game_over and not is_paused:
            if rotate_timer > 0:
                rotate_timer -= 1
                rotate_offset = random.choice([-1, 1])
            else:
                rotate_offset = 0

            if tetris_timer > 0:
                tetris_timer -= 1

            if is_clearing:
                lines = board.update_clear_animation()
                if lines > 0:
                    if lines == 4:
                        score += lines * 100 * level * 2
                        tetris_timer = 60
                    else:
                        score += lines * 100 * level
                    level += lines
                    is_clearing = False
                    figure = next_figure
                    next_figure = create_figure()
                    if not board.is_valid(figure):
                        game_over = True
            else:
                fall_timer += 1
                if fall_timer >= fall_speed:
                    fall_timer = 0
                    if board.is_valid(figure, new_y=figure.y + 1):
                        figure.y += 1
                    else:
                        board.lock(figure, screen)
                        if board.find_full_lines():
                            board.start_clear_animation()
                            is_clearing = True
                        else:
                            figure = next_figure
                            next_figure = create_figure()
                            if not board.is_valid(figure):
                                game_over = True

        draw_board_border(screen)
        board.draw(screen)
        if not game_over and not is_clearing:
            if not figure.is_bomb:
                draw_ghost(screen, figure, board)
            figure.x += rotate_offset
            draw_figure(screen, figure)
            figure.x -= rotate_offset
        draw_score(screen, score, level, font)
        draw_next_figure(screen, next_figure, font)

        if tetris_timer > 0:
            text = tetris_font.render("TETRIS!", True, (255, 215, 0))
            shadow = tetris_font.render("TETRIS!", True, (0, 0, 0))
            rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            shadow_rect = shadow.get_rect(center=(SCREEN_WIDTH // 2 + 4, SCREEN_HEIGHT // 2 + 4))
            screen.blit(shadow, shadow_rect)
            screen.blit(text, rect)

        if is_paused:
            overlay = pg.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pg.SRCALPHA)
            overlay.fill((0, 0, 0, 150))
            screen.blit(overlay, (0, 0))
            text = pause_font.render("PAUSED", True, WHITE)
            screen.blit(text, text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)))

        if game_over:
            text = font.render("GAME OVER", True, (255, 50, 50))
            screen.blit(text, (BOARD_X + 50, SCREEN_HEIGHT // 2))

        pg.display.update()
        clock.tick(FPS)

if __name__ == '__main__':
    main()