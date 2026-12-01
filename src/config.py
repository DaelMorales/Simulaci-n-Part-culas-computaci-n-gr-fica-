"""
Configuración global del Simulador Interactivo de Partículas y Fenómenos Físicos.
Define constantes de pantalla, colores, parámetros físicos y límites del sistema.
"""

# Dimensiones de ventana y renderizado
WIDTH = 1280
HEIGHT = 720
FPS = 60
TITLE = "Simulador Interactivo de Partículas y Fenómenos Físicos - ESCOM IPN"

# Paleta de colores (RGB)
COLOR_BG_NIGHT = (10, 14, 28)
COLOR_BG_STORM = (22, 28, 38)
COLOR_BG_WINTER = (28, 36, 48)
COLOR_GROUND = (18, 22, 32)
COLOR_UI_PANEL = (15, 20, 35, 210)
COLOR_TEXT_MAIN = (240, 244, 248)
COLOR_TEXT_ACCENT = (100, 210, 255)
COLOR_SUCCESS = (80, 220, 140)
COLOR_WARNING = (255, 190, 70)

# Paletas para Fuegos Artificiales
FIREWORK_PALETTES = [
    [(255, 70, 90), (255, 140, 60), (255, 220, 100)],    # Fuego cálido
    [(60, 180, 255), (120, 240, 255), (220, 250, 255)],   # Cian eléctrico
    [(190, 80, 255), (255, 100, 210), (255, 200, 240)],   # Neón magenta
    [(70, 255, 140), (180, 255, 90), (240, 255, 180)],    # Esmeralda
    [(255, 215, 0), (255, 255, 255), (255, 165, 0)]       # Dorado clásico
]

# Parámetros físicos por defecto (px/s^2)
GRAVITY_DEFAULT = 280.0
WIND_DEFAULT = 0.0
DRAG_AIR = 0.985

# Límites de partículas
MAX_PARTICLES = 4500
