import pygame
from circleshape import CircleShape
from constants import PLAYER_TURN_SPEED, PLAYER_SPEED  


class Player(CircleShape):
    def __init__(self, x, y, radius=20, rotation=0):
        super().__init__(x, y, radius)  # Assuming PLAYER_RADIUS is 20
        self.rotation = rotation

    def triangle(self):
        forward = pygame.Vector2(0, -1).rotate(self.rotation)  # Changed to point upward
        right = pygame.Vector2(1, 0).rotate(self.rotation) * self.radius / 1.5  # Changed to use proper right vector
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), 2)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt  # Assuming PLAYER_TURN_SPEED is 300

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
    
    def move(self, dt):
        direction = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += direction * PLAYER_SPEED * dt  # Assuming PLAYER_SPEED is 200


        