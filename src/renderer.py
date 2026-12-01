"""
Módulo de Renderizado y UI (HUD).
Gestiona la composición de escena, fondo atmosférico, malla de nieve acumulada,
silueta urbana de contexto y panel telemétrico interactivo.
"""

import pygame
from src.config import (
    WIDTH, HEIGHT, COLOR_BG_NIGHT, COLOR_BG_STORM, COLOR_BG_WINTER,
    COLOR_GROUND, COLOR_TEXT_MAIN, COLOR_TEXT_ACCENT, COLOR_SUCCESS, COLOR_WARNING
)
from src.emitters import ParticleSystemManager


class SceneRenderer:
    """Encargado de dibujar el entorno 2D, partículas y telemetría HUD."""

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        pygame.font.init()
        self.font_title = pygame.font.SysFont("consolas", 20, bold=True)
        self.font_hud = pygame.font.SysFont("consolas", 15)
        self.font_small = pygame.font.SysFont("consolas", 13)

        # Generar silueta arquitectónica de fondo (edificios)
        self.buildings = [
            (40, 170, 95), (145, 230, 80), (235, 140, 110), (360, 260, 90),
            (465, 190, 120), (600, 150, 85), (700, 240, 105), (820, 180, 95),
            (930, 275, 110), (1055, 165, 90), (1160, 210, 85)
        ]

    def _get_bg_color(self, mode: str) -> tuple[int, int, int]:
        if mode == "rain":
            return COLOR_BG_STORM
        if mode == "snow":
            return COLOR_BG_WINTER
        return COLOR_BG_NIGHT

    def render(self, manager: ParticleSystemManager, fps: float, show_hud: bool = True) -> None:
        # 1. Fondo atmosférico
        self.screen.fill(self._get_bg_color(manager.mode))

        # 2. Silueta urbana en segundo plano (profundidad visual)
        ground_y = manager.ground_y
        for bx, bh, bw in self.buildings:
            rect = pygame.Rect(bx, ground_y - bh, bw, bh)
            pygame.draw.rect(self.screen, (16, 22, 36), rect)
            pygame.draw.rect(self.screen, (28, 38, 58), rect, 1)

        # 3. Renderizado de todas las partículas activas
        for particle in manager.particles:
            particle.draw(self.screen, manager.sprite_cache)

        # 4. Suelo y acumulación dinámica de nieve
        pygame.draw.rect(self.screen, COLOR_GROUND, (0, ground_y, WIDTH, HEIGHT - ground_y))
        pygame.draw.line(self.screen, (55, 70, 95), (0, ground_y), (WIDTH, ground_y), 2)

        for i, height_val in enumerate(manager.snow_accumulation):
            if height_val > 0.2:
                x = i * 4
                h = int(height_val)
                pygame.draw.rect(self.screen, (235, 242, 255), (x, ground_y - h, 4, h))

        # 5. Panel HUD de telemetría y controles
        if show_hud:
            self._draw_hud(manager, fps)

    def _draw_hud(self, manager: ParticleSystemManager, fps: float) -> None:
        panel = pygame.Surface((420, 255), pygame.SRCALPHA)
        panel.fill((12, 16, 28, 205))
        pygame.draw.rect(panel, (70, 130, 180, 180), panel.get_rect(), 1, border_radius=8)

        fps_color = COLOR_SUCCESS if fps >= 50 else COLOR_WARNING
        lines = [
            ("SIMULADOR DE PARTÍCULAS Y FÍSICA", COLOR_TEXT_ACCENT, self.font_title),
            (f"FPS: {fps:5.1f}  |  Partículas: {len(manager.particles):4d}", fps_color, self.font_hud),
            (f"Modo Activo : {manager.mode.upper()}", COLOR_TEXT_MAIN, self.font_hud),
            (f"Gravedad    : {manager.gravity:6.1f} px/s²  [UP/DOWN]", COLOR_TEXT_MAIN, self.font_hud),
            (f"Viento      : {manager.wind:6.1f} px/s²  [LEFT/RIGHT]", COLOR_TEXT_MAIN, self.font_hud),
            (f"Intensidad  : {manager.intensity:5.2f}x        [+/-]", COLOR_TEXT_MAIN, self.font_hud),
            ("--------------------------------------------", (100, 120, 150), self.font_small),
            ("[1] Fuegos  [2] Lluvia  [3] Nieve  [4] Mixto", COLOR_TEXT_MAIN, self.font_small),
            ("[Clic Izq] Detonar Cohete  [ESPACIO] Auto", COLOR_TEXT_MAIN, self.font_small),
            ("[C] Limpiar Escena   [H] Ocultar/Ver HUD", COLOR_TEXT_MAIN, self.font_small),
        ]

        y_offset = 12
        for text, color, font in lines:
            surf = font.render(text, True, color)
            panel.blit(surf, (14, y_offset))
            y_offset += 23

        self.screen.blit(panel, (18, 18))
