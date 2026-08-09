"""Pantalla y menú principal de Atari Pong."""

import pygame

from config import WIDTH, HEIGHT, TITLE, WHITE, GRAY, DARK_GRAY


class MainMenu:
    """Representa el menú principal y gestiona su navegación."""

    def __init__(self, screen):
        self.screen = screen
        self.font_title = pygame.font.Font(None, 96)
        self.font_option = pygame.font.Font(None, 52)
        self.font_help = pygame.font.Font(None, 30)

        self.options = ["JUGAR", "SALIR"]
        self.selected = 0

    def handle_event(self, event):
        """Procesa el teclado y devuelve la acción seleccionada."""
        if event.type != pygame.KEYDOWN:
            return None

        if event.key in (pygame.K_UP, pygame.K_w):
            self.selected = (self.selected - 1) % len(self.options)

        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self.selected = (self.selected + 1) % len(self.options)

        elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
            return self.options[self.selected]

        return None

    def draw(self):
        """Dibuja el menú en pantalla."""
        self.screen.fill(BLACK)

        # Título
        title = self.font_title.render(TITLE, True, WHITE)
        title_rect = title.get_rect(center=(WIDTH // 2, 130))
        self.screen.blit(title, title_rect)

        # Línea decorativa central
        pygame.draw.line(
            self.screen,
            GRAY,
            (WIDTH // 2, 205),
            (WIDTH // 2, 395),
            3,
        )

        # Opciones
        for index, option in enumerate(self.options):
            is_selected = index == self.selected
            color = WHITE if is_selected else GRAY
            text = self.font_option.render(option, True, color)
            rect = text.get_rect(center=(WIDTH // 2, 260 + index * 90))

            if is_selected:
                pygame.draw.rect(
                    self.screen,
                    DARK_GRAY,
                    rect.inflate(55, 25),
                    border_radius=8,
                )

            self.screen.blit(text, rect)

        # Instrucciones
        help_text = self.font_help.render(
            "Flechas/W-S: mover    Enter/Espacio: seleccionar",
            True,
            GRAY,
        )
        help_rect = help_text.get_rect(center=(WIDTH // 2, HEIGHT - 45))
        self.screen.blit(help_text, help_rect)


def show_menu(screen):
    """Ejecuta el menú hasta que se seleccione una opción."""
    clock = pygame.time.Clock()
    menu = MainMenu(screen)

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "SALIR"

            action = menu.handle_event(event)

            if action == "JUGAR":
                return "JUGAR"

            if action == "SALIR":
                return "SALIR"

        menu.draw()
        pygame.display.flip()
        clock.tick(60)

    return "SALIR"
