"""Configuration values for the simulation."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class SimulationConfig:
    """Immutable settings shared by the simulation components."""

    width: int = 960
    height: int = 640
    frames_per_second: int = 120
    gravity: float = 900.0
    gravity_step: float = 100.0
    minimum_gravity: float = 0.0
    maximum_gravity: float = 2400.0
    restitution: float = 0.82
    floor_friction: float = 0.992
    ball_radius: int = 28
    background_color: tuple[int, int, int] = (20, 24, 34)
    ball_color: tuple[int, int, int] = (74, 181, 255)
    shadow_color: tuple[int, int, int] = (8, 10, 16)
    text_color: tuple[int, int, int] = (230, 235, 244)
