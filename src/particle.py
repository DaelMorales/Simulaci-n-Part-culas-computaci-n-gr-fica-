"""
Módulo de definición de entidades gráficas (Partículas).
Implementa integración de Euler semi-implícita, ciclo de vida,
transformaciones vectoriales y renderizado con Alpha Blending.
"""

import math
import pygame


class Particle:
    """Representa una partícula individual con propiedades físicas y visuales."""

    def __init__(
        self,
        x: float,
        y: float,
        vx: float,
        vy: float,
        color: tuple[int, int, int],
        size: float,
        lifetime: float,
        gravity_scale: float = 1.0,
        drag: float = 0.99,
        shape: str = "circle",
        glow: bool = False,
        trail: bool = False
    ):
        self.x = x
        self.y = y
        self.prev_x = x
        self.prev_y = y
        self.vx = vx
        self.vy = vy
        self.color = color
        self.size = size
        self.initial_size = size
        self.lifetime = lifetime
        self.max_lifetime = max(lifetime, 0.001)
        self.gravity_scale = gravity_scale
        self.drag = drag
        self.shape = shape
        self.glow = glow
        self.trail = trail
        self.alive = True
        self.angle = 0.0
        self.angular_vel = 0.0

    def update(self, dt: float, gravity: float, wind: float) -> None:
        """Actualiza cinemática mediante integración de Euler semi-implícita."""
        if not self.alive:
            return

        self.prev_x = self.x
        self.prev_y = self.y

        # Aplicar fuerzas externas (Gravedad y Viento)
        ax = wind * self.gravity_scale
        ay = gravity * self.gravity_scale

        # Actualizar velocidad con resistencia aerodinámica (drag)
        self.vx = (self.vx + ax * dt) * (self.drag ** (dt * 60))
        self.vy = (self.vy + ay * dt) * (self.drag ** (dt * 60))

        # Actualizar posición
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.angle += self.angular_vel * dt

        # Reducir tiempo de vida
        self.lifetime -= dt
        if self.lifetime <= 0:
            self.alive = False

    @property
    def life_ratio(self) -> float:
        """Retorna proporción de vida restante [0.0, 1.0]."""
        return max(0.0, min(1.0, self.lifetime / self.max_lifetime))

    def draw(self, surface: pygame.Surface, sprite_cache: dict) -> None:
        """Renderiza la partícula con transparencia (alpha blending) o estela."""
        if not self.alive:
            return

        ratio = self.life_ratio
        alpha = int(255 * ratio)

        if self.shape == "streak":
            # Renderizado de gota de lluvia como segmento orientado por vector velocidad
            end_x = self.x - self.vx * 0.035
            end_y = self.y - self.vy * 0.035
            pygame.draw.line(
                surface,
                self.color,
                (int(self.x), int(self.y)),
                (int(end_x), int(end_y)),
                max(1, int(self.size))
            )
            return

        if self.trail:
            pygame.draw.line(
                surface,
                self.color,
                (int(self.prev_x), int(self.prev_y)),
                (int(self.x), int(self.y)),
                max(1, int(self.size * 0.8))
            )

        current_radius = max(1, int(self.initial_size * (0.4 + 0.6 * ratio)))

        if self.glow:
            # Uso de textura pre-renderizada con mezcla aditiva (BLEND_ADD)
            key = (self.color, current_radius)
            sprite = sprite_cache.get(key)
            if sprite is None:
                sprite = self._create_glow_sprite(self.color, current_radius)
                sprite_cache[key] = sprite
            sprite.set_alpha(alpha)
            rect = sprite.get_rect(center=(int(self.x), int(self.y)))
            surface.blit(sprite, rect, special_flags=pygame.BLEND_ADD)
        else:
            # Partícula estándar con canal alfa
            diam = current_radius * 2
            temp_surf = pygame.Surface((diam, diam), pygame.SRCALPHA)
            rgba = (*self.color, alpha)
            pygame.draw.circle(temp_surf, rgba, (current_radius, current_radius), current_radius)
            surface.blit(temp_surf, (int(self.x - current_radius), int(self.y - current_radius)))

    @staticmethod
    def _create_glow_sprite(color: tuple[int, int, int], radius: int) -> pygame.Surface:
        """Genera un sprite circular con gradiente radial para simular emisión luminosa."""
        glow_radius = radius * 3
        surf = pygame.Surface((glow_radius * 2, glow_radius * 2), pygame.SRCALPHA)
        for r in range(glow_radius, 0, -1):
            factor = (1.0 - (r / glow_radius)) ** 2
            alpha = int(180 * factor)
            pygame.draw.circle(surf, (*color, alpha), (glow_radius, glow_radius), r)
        pygame.draw.circle(surf, (255, 255, 255, 230), (glow_radius, glow_radius), max(1, radius // 2))
        return surf
