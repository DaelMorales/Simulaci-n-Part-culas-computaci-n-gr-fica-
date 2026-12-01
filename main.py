"""
Punto de entrada principal del Simulador Interactivo de Partículas y Fenómenos Físicos.
Asignatura: Graficación por Computadora (Semestre Agosto-Diciembre 2026)
Autor: Dael Erandi Morales Cruz - ESCOM IPN
"""

import sys
import pygame
from src.config import WIDTH, HEIGHT, FPS, TITLE
from src.emitters import ParticleSystemManager
from src.renderer import SceneRenderer


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    manager = ParticleSystemManager()
    renderer = SceneRenderer(screen)
    show_hud = True

    # Lanzar ráfaga inicial de bienvenida
    manager.spawn_firework(WIDTH * 0.35, HEIGHT * 0.28)
    manager.spawn_firework(WIDTH * 0.65, HEIGHT * 0.25)

    running = True
    while running:
        dt = min(clock.tick(FPS) / 1000.0, 0.05)  # Delta time acotado para estabilidad física

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mx, my = pygame.mouse.get_pos()
                manager.spawn_firework(mx, my)

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_1:
                    manager.mode = "fireworks"
                elif event.key == pygame.K_2:
                    manager.mode = "rain"
                elif event.key == pygame.K_3:
                    manager.mode = "snow"
                elif event.key == pygame.K_4:
                    manager.mode = "combined"
                elif event.key == pygame.K_SPACE:
                    manager.auto_fireworks = not manager.auto_fireworks
                elif event.key == pygame.K_c:
                    manager.clear()
                elif event.key == pygame.K_h:
                    show_hud = not show_hud
                elif event.key in (pygame.K_PLUS, pygame.K_EQUALS, pygame.K_KP_PLUS):
                    manager.intensity = min(2.5, round(manager.intensity + 0.2, 2))
                elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    manager.intensity = max(0.2, round(manager.intensity - 0.2, 2))

        # Controles continuos de física (Gravedad y Viento)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            manager.gravity = max(0.0, manager.gravity - 220.0 * dt)
        if keys[pygame.K_DOWN]:
            manager.gravity = min(900.0, manager.gravity + 220.0 * dt)
        if keys[pygame.K_LEFT]:
            manager.wind = max(-450.0, manager.wind - 260.0 * dt)
        if keys[pygame.K_RIGHT]:
            manager.wind = min(450.0, manager.wind + 260.0 * dt)

        manager.update(dt)
        renderer.render(manager, clock.get_fps(), show_hud=show_hud)
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
