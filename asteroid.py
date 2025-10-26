from circleshape import CircleShape
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(
            x, y, radius
        )  # Initialize base CircleShape with position and radius

    def draw(self, screen):
        pygame.draw.circle(
            screen, "gray", (int(self.position.x), int(self.position.y)), self.radius, 2
        )

    def update(self, dt):
        # Integrate position
        self.position += self.velocity * dt

        # Screen wrapping
        if self.position.x < 0:
            self.position.x += SCREEN_WIDTH
        elif self.position.x > SCREEN_WIDTH:
            self.position.x -= SCREEN_WIDTH

        if self.position.y < 0:
            self.position.y += SCREEN_HEIGHT
        elif self.position.y > SCREEN_HEIGHT:
            self.position.y -= SCREEN_HEIGHT
