import pygame
from circleshape import CircleShape
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_TURN_SPEED, PLAYER_SPEED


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

    def rotate(self, amount):
        # amount in degrees
        self.rotation += amount

    def update(self, dt):
        keys = pygame.key.get_pressed()

        # support both WASD and arrow keys for rotation/thrust
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            # rotate left
            self.rotation += PLAYER_TURN_SPEED * dt
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            # rotate right
            self.rotation -= PLAYER_TURN_SPEED * dt

        # thrust forward (W or Up)
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            forward = pygame.Vector2(0, -1).rotate(self.rotation)
            self.velocity += forward * PLAYER_SPEED * dt

        # optional reverse (S or Down)
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            backward = pygame.Vector2(0, 1).rotate(self.rotation)
            self.velocity += backward * PLAYER_SPEED * dt

        # integrate position
        self.position += self.velocity * dt

        # screen wrapping
        if self.position.x < 0:
            self.position.x += SCREEN_WIDTH
        elif self.position.x > SCREEN_WIDTH:
            self.position.x -= SCREEN_WIDTH

        if self.position.y < 0:
            self.position.y += SCREEN_HEIGHT
        elif self.position.y > SCREEN_HEIGHT:
            self.position.y -= SCREEN_HEIGHT


        