"""Ball physics and drawing behavior."""

from dataclasses import dataclass

import pygame


@dataclass(slots=True)
class Ball:
    """A circular rigid body with simple Euler-integrated physics."""

    position: pygame.Vector2
    velocity: pygame.Vector2
    radius: int
    color: tuple[int, int, int]

    def update(
        self,
        delta_time: float,
        gravity: float,
        bounds: pygame.Rect,
        restitution: float,
        floor_friction: float,
    ) -> None:
        """Advance the ball and resolve collisions with the window bounds."""
        self.velocity.y += gravity * delta_time
        self.position += self.velocity * delta_time
        self._resolve_collisions(bounds, restitution, floor_friction)

    def _resolve_collisions(
        self,
        bounds: pygame.Rect,
        restitution: float,
        floor_friction: float,
    ) -> None:
        left = bounds.left + self.radius
        right = bounds.right - self.radius
        ceiling = bounds.top + self.radius
        floor = bounds.bottom - self.radius

        if self.position.x < left:
            self.position.x = left
            self.velocity.x = abs(self.velocity.x) * restitution
        elif self.position.x > right:
            self.position.x = right
            self.velocity.x = -abs(self.velocity.x) * restitution

        if self.position.y < ceiling:
            self.position.y = ceiling
            self.velocity.y = abs(self.velocity.y) * restitution
        elif self.position.y > floor:
            self.position.y = floor
            self.velocity.y = -abs(self.velocity.y) * restitution
            self.velocity.x *= floor_friction

            if abs(self.velocity.y) < 12.0:
                self.velocity.y = 0.0

    def draw(self, surface: pygame.Surface, shadow_color: tuple[int, int, int]) -> None:
        """Render a soft-looking shadow and the ball."""
        center = (round(self.position.x), round(self.position.y))
        shadow_center = (center[0] + 8, center[1] + 10)
        pygame.draw.circle(surface, shadow_color, shadow_center, self.radius)
        pygame.draw.circle(surface, self.color, center, self.radius)
        pygame.draw.circle(surface, (180, 225, 255), center, self.radius, width=2)
