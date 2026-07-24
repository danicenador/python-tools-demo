"""Command-line entry point."""

import pygame

from bouncing_ball.config import SimulationConfig
from bouncing_ball.simulation import Simulation


def main() -> None:
    """Initialize Pygame, run the simulation, and always clean up."""
    pygame.init()
    pygame.display.set_caption("Bouncing Ball — uv, Ruff & ty demo")

    try:
        Simulation(SimulationConfig()).run()
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
