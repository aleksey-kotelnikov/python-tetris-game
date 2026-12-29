def show_start_screen(screen, font):
    """Отображает меню выбора сложности и темы.
    
    Returns:
        tuple: (fall_speed, theme_key)
    """
    from constants import THEMES
    
    title_font = pg.font.SysFont('arial', 80, bold=True)
    text_font = pg.font.SysFont('arial', 36)
    theme_keys = list(THEMES.keys())
    theme_idx = 0
    
    while True:
        screen.fill(BLACK)
        
        title = title_font.render("TETRIS", True, WHITE)
        screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4)))
        
        inst = text_font.render("Press 1, 2, 3 for difficulty", True, GRAY)
        screen.blit(inst, inst.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100)))
        
        easy = text_font.render("1 - EASY", True, (0, 255, 0))
        normal = text_font.render("2 - NORMAL", True, (255, 255, 0))
        hard = text_font.render("3 - HARD", True, (255, 50, 50))
        
        screen.blit(easy, easy.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20)))
        screen.blit(normal, normal.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 70)))
        screen.blit(hard, hard.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 120)))
        
        theme_name = THEMES[theme_keys[theme_idx]]["name"]
        theme_text = text_font.render(f"Press T to change theme: {theme_name}", True, WHITE)
        screen.blit(theme_text, theme_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 100)))
        
        pg.display.update()
        
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                raise SystemExit
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_t:
                    theme_idx = (theme_idx + 1) % len(theme_keys)
                if event.key == pg.K_1:
                    return DIFFICULTY_EASY, theme_keys[theme_idx]
                if event.key == pg.K_2:
                    return DIFFICULTY_NORMAL, theme_keys[theme_idx]
                if event.key == pg.K_3:
                    return DIFFICULTY_HARD, theme_keys[theme_idx]