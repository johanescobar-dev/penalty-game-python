# Penalty Game Python

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![CLI](https://img.shields.io/badge/Interface-CLI-333333)
![Dependencies](https://img.shields.io/badge/Dependencies-None-success)

Juego de consola que simula una tanda de tres penales contra un portero con movimientos aleatorios. Proyecto introductorio orientado a practicar lógica de programación con Python.

## Funcionalidades

- Tres intentos por partida.
- Selección de dirección: izquierda, centro o derecha.
- Dirección del portero generada con `random.randint(1, 3)`.
- Validación de opciones y manejo de entradas no numéricas.
- Conteo de goles y evaluación final según el resultado (0 a 3).

## Tecnologías

Python 3 y su biblioteca estándar (`random`). No requiere paquetes externos.

## Instalación y ejecución

Requisito: Python 3 instalado.

```bash
git clone https://github.com/johanescobar-dev/penalty-game-python.git
cd penalty-game-python
python Main.py
```

En sistemas donde Python 3 se invoca con `python3`, utiliza `python3 Main.py`.

## Cómo jugar

Introduce `1` para izquierda, `2` para centro o `3` para derecha. Si el portero elige la misma dirección, ataja el penal; en caso contrario, se suma un gol. Las entradas inválidas no consumen intentos.

## Flujo del juego

```mermaid
flowchart TD
    A[Inicializar goles e intentos] --> B{Quedan intentos?}
    B -->|Sí| C[Solicitar dirección]
    C --> D{Entrada válida?}
    D -->|No| C
    D -->|Sí| E[Generar dirección del portero]
    E --> F{Coinciden las direcciones?}
    F -->|Sí| G[Atajada]
    F -->|No| H[Sumar gol]
    G --> I[Incrementar intentos]
    H --> I
    I --> B
    B -->|No| J[Mostrar resultado final]
```

## Estructura

```text
penalty-game-python/
├── .gitignore
├── Main.py
└── README.md
```

## Conceptos aplicados

- Variables y contadores.
- Bucles `while` y condicionales `if`, `elif`, `else`.
- Manejo de excepciones mediante `try` y `except ValueError`.
- Generación de números pseudoaleatorios.
- Entrada y salida por consola.

## Verificación

Se comprobó el código mediante ejecución controlada con entradas simuladas y direcciones del portero predeterminadas, cubriendo resultados de 0, 1, 2 y 3 goles y entradas inválidas. El repositorio no incluye una suite de pruebas automatizadas.

## Limitaciones y mejoras futuras

- Actualmente solo admite tres intentos y no ofrece reinicio de partida.
- La lógica se encuentra en un único archivo sin funciones propias.
- No incluye interfaz gráfica ni historial persistente.
- Una opción numérica fuera de rango vuelve a solicitar la entrada sin explicar el error.
- Se podrían incorporar funciones, pruebas unitarias y manejo de interrupciones de entrada.

## Autor

[Johan Escobar](https://github.com/johanescobar-dev)

Proyecto de aprendizaje de Python.
