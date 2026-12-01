"""
Módulo de Emisores y Sistemas de Partículas.
Implementa tres fenómenos físicos principales:
1. Fuegos Artificiales (Cohetes ascendentes + explosiones radiales/anillo/corazón + chispas).
2. Lluvia Dinámica (Gotas con inclinación por viento + salpicaduras al colisionar con el suelo).
3. Nieve Dinámica (Copos con oscilación sinusoidal + acumulación en superficie).
"""

import math
import random
from src.particle import Particle
from src.config import WIDTH, HEIGHT, FIREWORK_PALETTES, MAX_PARTICLES


class FireworkRocket:
    """Cohete pirotécnico que asciende y detona en un patrón geométrico."""

    def __init__(self, x: float, target_y: float, palette: list, pattern: str = "sphere"):
        self.x = x
        self.y = HEIGHT - 35
        self.target_y = target_y
        self.vx = random.uniform(-35, 35)
        self.vy = -random.uniform(520, 680)
        self.palette = palette
        self.pattern = pattern
        self.exploded = False
        self.trail_timer = 0.0

    def update(self, dt: float, gravity: float, wind: float, particles: list[Particle]) -> None:
        if self.exploded:
            return

        self.vx += wind * 0.25 * dt
        self.vy += gravity * 0.45 * dt
        self.x += self.vx * dt
        self.y += self.vy * dt

        # Generar estela de ascenso
        self.trail_timer += dt
        if self.trail_timer >= 0.015 and len(particles) < MAX_PARTICLES:
            self.trail_timer = 0.0
            particles.append(
                Particle(
                    x=self.x + random.uniform(-2, 2),
                    y=self.y,
                    vx=random.uniform(-15, 15),
                    vy=random.uniform(20, 60),
                    color=(255, 210, 140),
                    size=2.5,
                    lifetime=random.uniform(0.25, 0.45),
                    gravity_scale=0.1,
                    glow=True
                )
            )

        # Detonar al alcanzar altura objetivo o velocidad vertical cercana a cero
        if self.vy >= -40 or self.y <= self.target_y:
            self.explode(particles)

    def explode(self, particles: list[Particle]) -> None:
        self.exploded = True
        count = random.randint(90, 150)
        base_color = random.choice(self.palette)

        for i in range(count):
            if len(particles) >= MAX_PARTICLES:
                break

            color = random.choice(self.palette) if random.random() < 0.45 else base_color

            if self.pattern == "ring":
                angle = (2 * math.pi * i) / count
                speed = random.uniform(210, 240)
                vx = math.cos(angle) * speed
                vy = math.sin(angle) * speed
            elif self.pattern == "heart":
                t = (2 * math.pi * i) / count
                hx = 16 * (math.sin(t) ** 3)
                hy = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
                scale = random.uniform(11.0, 13.5)
                vx = hx * scale
                vy = hy * scale
            else:  # "sphere"
                angle = random.uniform(0, 2 * math.pi)
                speed = random.uniform(40, 270) * math.sqrt(random.random())
                vx = math.cos(angle) * speed
                vy = math.sin(angle) * speed

            particles.append(
                Particle(
                    x=self.x,
                    y=self.y,
                    vx=vx,
                    vy=vy,
                    color=color,
                    size=random.uniform(2.5, 4.2),
                    lifetime=random.uniform(1.1, 1.9),
                    gravity_scale=0.55,
                    drag=0.965,
                    glow=True,
                    trail=True
                )
            )


class ParticleSystemManager:
    """Administra todos los emisores activos, colisiones con suelo y estado atmosférico."""

    def __init__(self):
        self.particles: list[Particle] = []
        self.rockets: list[FireworkRocket] = []
        self.sprite_cache: dict = {}

        # Modos activos
        self.mode = "fireworks"  # "fireworks", "rain", "snow", "combined"
        self.auto_fireworks = True
        self.firework_timer = 0.0
        self.intensity = 1.0  # Multiplicador de tasa de emisión [0.2, 2.5]

        # Física
        self.gravity = 280.0
        self.wind = 0.0
        self.ground_y = HEIGHT - 35
        self.snow_accumulation = [0.0] * (WIDTH // 4)

    def spawn_firework(self, x: float | None = None, target_y: float | None = None) -> None:
        px = x if x is not None else random.uniform(160, WIDTH - 160)
        py = target_y if target_y is not None else random.uniform(110, HEIGHT * 0.45)
        palette = random.choice(FIREWORK_PALETTES)
        pattern = random.choice(["sphere", "sphere", "ring", "heart"])
        self.rockets.append(FireworkRocket(px, py, palette, pattern))

    def _emit_rain(self, dt: float) -> None:
        drops_to_spawn = int(420 * self.intensity * dt)
        for _ in range(drops_to_spawn):
            if len(self.particles) >= MAX_PARTICLES:
                break
            x = random.uniform(-250, WIDTH + 250)
            y = random.uniform(-40, -5)
            vy = random.uniform(580, 780)
            vx = self.wind * 0.85 + random.uniform(-15, 15)
            shade = random.randint(150, 215)
            self.particles.append(
                Particle(
                    x=x,
                    y=y,
                    vx=vx,
                    vy=vy,
                    color=(shade, shade + 20, 255),
                    size=random.uniform(1.2, 2.0),
                    lifetime=2.2,
                    gravity_scale=1.1,
                    drag=0.998,
                    shape="streak"
                )
            )

    def _emit_snow(self, dt: float) -> None:
        flakes_to_spawn = int(160 * self.intensity * dt)
        for _ in range(flakes_to_spawn):
            if len(self.particles) >= MAX_PARTICLES:
                break
            x = random.uniform(-150, WIDTH + 150)
            y = random.uniform(-30, -5)
            vy = random.uniform(55, 125)
            vx = self.wind * 0.5 + random.uniform(-25, 25)
            bright = random.randint(220, 255)
            self.particles.append(
                Particle(
                    x=x,
                    y=y,
                    vx=vx,
                    vy=vy,
                    color=(bright, bright, 255),
                    size=random.uniform(2.0, 4.5),
                    lifetime=9.0,
                    gravity_scale=0.12,
                    drag=0.992,
                    shape="circle",
                    glow=False
                )
            )

    def _spawn_splash(self, x: float, y: float) -> None:
        """Genera micro-partículas de salpicadura al impactar gotas de lluvia en el piso."""
        for _ in range(3):
            if len(self.particles) >= MAX_PARTICLES:
                break
            self.particles.append(
                Particle(
                    x=x,
                    y=y - 1,
                    vx=random.uniform(-65, 65),
                    vy=random.uniform(-110, -45),
                    color=(180, 210, 255),
                    size=1.8,
                    lifetime=random.uniform(0.18, 0.32),
                    gravity_scale=1.2,
                    drag=0.95
                )
            )

    def update(self, dt: float) -> None:
        # 1. Emisión según modo activo
        if self.mode in ("fireworks", "combined") and self.auto_fireworks:
            self.firework_timer += dt * self.intensity
            if self.firework_timer >= 0.85:
                self.firework_timer = 0.0
                self.spawn_firework()

        if self.mode in ("rain", "combined"):
            self._emit_rain(dt)

        if self.mode in ("snow", "combined"):
            self._emit_snow(dt)

        # 2. Actualizar cohetes
        for rocket in self.rockets:
            rocket.update(dt, self.gravity, self.wind, self.particles)
        self.rockets = [r for r in self.rockets if not r.exploded]

        # 3. Actualizar partículas y evaluar colisiones con el suelo
        alive_particles = []
        for p in self.particles:
            if p.shape == "circle" and not p.glow and p.gravity_scale < 0.2:
                # Turbulencia sinusoidal para copos de nieve
                p.vx += math.sin(p.lifetime * 4.0 + p.y * 0.03) * 28.0 * dt

            p.update(dt, self.gravity, self.wind)

            # Detección de colisión con superficie terrestre
            if p.alive and p.y >= self.ground_y:
                if p.shape == "streak":
                    # Salpicadura de lluvia
                    if random.random() < 0.35:
                        self._spawn_splash(p.x, self.ground_y)
                    p.alive = False
                elif not p.glow and p.gravity_scale < 0.2:
                    # Acumulación de nieve en malla discreta
                    idx = int(p.x // 4)
                    if 0 <= idx < len(self.snow_accumulation):
                        self.snow_accumulation[idx] = min(28.0, self.snow_accumulation[idx] + 0.35)
                    p.alive = False
                else:
                    # Rebote amortiguado para chispas pirotécnicas
                    p.y = self.ground_y - 1
                    p.vy = -p.vy * 0.38
                    p.vx *= 0.75

            if p.alive and -350 <= p.x <= WIDTH + 350 and p.y <= HEIGHT + 50:
                alive_particles.append(p)

        self.particles = alive_particles

        # Disipación gradual de nieve cuando no está nevando
        if self.mode not in ("snow", "combined"):
            for i in range(len(self.snow_accumulation)):
                if self.snow_accumulation[i] > 0:
                    self.snow_accumulation[i] = max(0.0, self.snow_accumulation[i] - 2.5 * dt)

    def clear(self) -> None:
        self.particles.clear()
        self.rockets.clear()
        self.snow_accumulation = [0.0] * (WIDTH // 4)
