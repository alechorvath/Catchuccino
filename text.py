import pygame.font

pygame.font.init()

def render(surface, color, text, font, size, x_y, centered=(False, False), alpha=255):
    load_font = pygame.font.Font(f'assets/fonts/{font}', size)
    rend_text = load_font.render(text, True, pygame.Color(color))
    rend_text.set_alpha(alpha)
    if centered[0]:
        text_rect = rend_text.get_rect()
        x = x_y[0] - text_rect.width / 2
    else:
        x = x_y[0]
    if centered[1]:
        text_rect = rend_text.get_rect()
        y = x_y[1] - text_rect.height / 2
    else:
        y = x_y[1]
    surface.blit(rend_text, (x, y))
