# Bouncing Ball Demo

A small, deliberately **almost-clean** Pygame project that shows how Python can run
code that still contains maintainability and typing problems.

- `uv` manages Python, the environment, dependencies, and commands.
- Ruff can reveal quality issues that Python itself accepts.
- ty can reveal type contradictions that do not stop Python from starting the program.
- The application still follows a maintainable structure with focused classes,
  functions, constants, and clear responsibilities.

Ruff and ty are intentionally **not project dependencies**. Run them ephemerally with
`uvx`, which keeps the application dependencies focused on Pygame.

## Run it

```bash
uv sync
uv run bouncing-ball
```

Controls:

- **Space**: pause/resume
- **R**: reset the ball
- **Up/Down**: increase/decrease gravity
- **Escape**: quit

## Tooling demo

First, compile the package to show that Python accepts it:

```bash
uv run python -m compileall src
```

Then run the application normally. Afterward, inspect the same working code with:

```bash
uvx ruff check .
uvx ruff format --check .
uvx ty check
```

The findings are integrated into real application paths rather than isolated examples:

1. `statistics` is imported by the simulation module but never used.
2. A debug label is calculated during rendering but never displayed.
3. `adjusted_gravity` is used by both gravity controls but lacks type annotations.
4. `_make_ball` is used to create/reset the ball, but its declared return type is
   deliberately `str` even though it returns a `Ball`.

These problems do not prevent Python from compiling or running the simulator. Ruff and
ty make them visible before they become maintenance problems. After the demo, fix the
findings and rerun both checks.

## Structure

```text
src/bouncing_ball/
├── __init__.py
├── ball.py
├── config.py
├── main.py
└── simulation.py
```
