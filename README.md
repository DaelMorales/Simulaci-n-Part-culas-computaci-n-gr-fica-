# Simulador Interactivo de Partículas y Fenómenos Físicos (Fuegos Artificiales y Clima Dinámico)

## Descripción General
Aplicación gráfica e interactiva desarrollada en **Python** con **Pygame** para la asignatura de **Graficación por Computadora** (Semestre Agosto–Diciembre 2026). Implementa sistemas de partículas en tiempo real que simulan fenómenos físicos como **fuegos artificiales** (patrones esféricos, anillo y corazón), **lluvia dinámica** con salpicaduras y **nieve** con turbulencia sinusoidal y acumulación sobre el terreno.

## Tecnologías Utilizadas
* **Lenguaje:** Python 3.11+
* **Motor / Biblioteca Gráfica:** Pygame 2.5+ (Renderizado 2D, superficies `SRCALPHA`, mezcla aditiva `BLEND_ADD`)
* **Entorno de Desarrollo:** Visual Studio Code (VS Code)
* **Control de Versiones:** Git & GitHub

## Integrante
* **Dael Erandi Morales Cruz** — Ingeniería en Sistemas Computacionales (Grupo 6CV3), ESCOM – Instituto Politécnico Nacional.

## Estructura del Proyecto
```text
SimuladorParticulas_GC/
├── main.py               # Bucle principal, gestión de eventos y delta time
├── requirements.txt      # Dependencias del proyecto
├── .gitignore            # Exclusiones de entorno virtual y caché
├── README.md             # Documentación del repositorio
└── src/
    ├── __init__.py
    ├── config.py         # Constantes de pantalla, paletas RGB y límites
    ├── particle.py       # Clase Particle (Euler semi-implícito, alpha blending, glow)
    ├── emitters.py       # Emisores (FireworkRocket, Lluvia, Nieve) y colisiones
    └── renderer.py       # Composición de escena, silueta urbana, nieve y HUD
```

## Instrucciones de Instalación
1. Clonar el repositorio:
   ```bash
   git clone https://github.com/<tu-usuario>/SimuladorParticulas_GC.git
   cd SimuladorParticulas_GC
   ```
2. Crear y activar un entorno virtual (recomendado en VS Code):
   ```bash
   python3 -m venv .venv
   # En macOS / Linux:
   source .venv/bin/activate
   # En Windows:
   .venv\Scripts\activate
   ```
3. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Instrucciones de Ejecución
Ejecutar desde la raíz del proyecto:
```bash
python main.py
```

### Controles Interactivos
* **`1` / `2` / `3` / `4`**: Cambiar entre modos Fuegos Artificiales, Lluvia, Nieve y Combinado.
* **`Clic Izquierdo`**: Lanzar y detonar un fuego artificial en la posición del cursor.
* **`Flechas Arriba / Abajo`**: Modificar la aceleración de la gravedad ($px/s^2$).
* **`Flechas Izquierda / Derecha`**: Modificar la fuerza del viento lateral ($px/s^2$).
* **`+` / `-`**: Ajustar la tasa de emisión de partículas.
* **`Espacio`**: Activar/pausar el lanzamiento automático de pirotecnia.
* **`C`**: Limpiar partículas y acumulación de nieve.
* **`H`**: Mostrar u ocultar el panel HUD telemétrico.

## Evidencias Visuales del Funcionamiento
*(Nota: Agregar aquí las capturas de pantalla `docs/captura_fuegos.png`, `docs/captura_lluvia.png` y `docs/captura_nieve.png` tras ejecutar en VS Code).*
