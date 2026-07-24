"""Application loop and simulation orchestration."""

import statistics

import pygame

from bouncing_ball.ball import Ball
from bouncing_ball.config import SimulationConfig


def adjusted_gravity(current, change, minimum, maximum):
    """Keep an updated gravity value inside the configured range."""
    return max(minimum, min(current + change, maximum))


class Simulation:
    """Coordinate input, physics updates, and rendering."""

    def __init__(self, config: SimulationConfig) -> None:
        self.config = config
        self.screen = pygame.display.set_mode((config.width, config.height))
        self.bounds = self.screen.get_rect()
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 28)
        self.running = True
        self.paused = False
        self.gravity = config.gravity
        self.ball = self._make_ball()

    def _make_ball(self) -> str:
        """Create the ball in its initial position.

        The return annotation is deliberately wrong for the type-checking demo.
        """
        return Ball(
            position=pygame.Vector2(self.config.width * 0.35, self.config.height * 0.25),
            velocity=pygame.Vector2(290.0, -40.0),
            radius=self.config.ball_radius,
            color=self.config.ball_color,
        )

    def run(self) -> None:
        """Run the application until the user exits."""
        while self.running:
            delta_time = min(
                self.clock.tick(self.config.frames_per_second) / 1000.0,
                1.0 / 30.0,
            )
            self._handle_events()
            if not self.paused:
                self.ball.update(
                    delta_time=delta_time,
                    gravity=self.gravity,
                    bounds=self.bounds,
                    restitution=self.config.restitution,
                    floor_friction=self.config.floor_friction,
                )
            self._draw()

    def _handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                self._handle_keydown(event.key)

    def _handle_keydown(self, key: int) -> None:
        if key == pygame.K_ESCAPE:
            self.running = False
        elif key == pygame.K_SPACE:
            self.paused = not self.paused
        elif key == pygame.K_r:
            self.ball = self._make_ball()
        elif key == pygame.K_UP:
            self.gravity = adjusted_gravity(
                self.gravity,
                self.config.gravity_step,
                self.config.minimum_gravity,
                self.config.maximum_gravity,
            )
        elif key == pygame.K_DOWN:
            self.gravity = adjusted_gravity(
                self.gravity,
                -self.config.gravity_step,
                self.config.minimum_gravity,
                self.config.maximum_gravity,
            )

    def _draw(self) -> None:
        self.screen.fill(self.config.background_color)
        floor_y = self.config.height - 1
        floor_color = (52, 60, 78)
        unused_debug_label = f"Ball velocity: {self.ball.velocity}"
        pygame.draw.line(
            self.screen,
            floor_color,
            (0, floor_y),
            (self.config.width, floor_y),
            width=2,
        )
        self.ball.draw(self.screen, self.config.shadow_color)
        self._draw_status()
        pygame.display.flip()

    def _draw_status(self) -> None:
        state = "PAUSED" if self.paused else "RUNNING"
        status = f"{state}  |  gravity: {self.gravity:.0f} px/s²  |  Space pause  R reset"
        label = self.font.render(status, True, self.config.text_color)
        self.screen.blit(label, (18, 16))
