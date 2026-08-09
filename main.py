"""Punto de entrada de la primera versión de Atari Pong."""

import pygame

from config import WIDTH, HEIGHT, FPS, TITLE, BLACK, WHITE
from menu import show_menu


def show_message(screen, message):
    """Muestra temporalmente un mensaje mientras el juego aún no está implementado."""
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 58)
    small_font = pygame.font.Font(None, 30)

    waiting = True

    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RETURN, pygame.K_ESCAPE, pygame.K_SPACE):
                    waiting = False

        screen.fill(BLACK)

        text = font.render(message, True, WHITE)
        text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30))
        screen.blit(text, text_rect)

        instruction = small_font.render(
            "Presiona Enter/Espacio para volver al menú",
            True,
            WHITE,
        )
        instruction_rect = instruction.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 40))
        screen.blit(instruction, instruction_rect)

        pygame.display.flip()
        clock.tick(FPS)

    return True


def main():
    """Inicializa Pygame y ejecuta el ciclo principal."""
    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(TITLE)

    running = True

    while running:
        action = show_menu(screen)

        if action == "JUGAR":
            # En esta primera versión, la partida todavía no está implementada.
            running = show_message(screen, "MODO JUEGO - PRÓXIMAMENTE")

        elif action == "SALIR":
            running = False

    pygame.quit()


if __name__ == "__main__":
    main()
