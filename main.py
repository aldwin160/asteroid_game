import pygame
from player import Player
from constants import *


def main():
    pygame.init()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    print(player)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print("Starting Asteroids!", "asd")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    clock = pygame.time.Clock()
    dt = 0
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0, 0, 0))  # fill screen with black
        player.draw(screen)  # draw the player
        pygame.display.flip()  # update display
        dt = clock.tick(60) / 1000  # limit to 60 FPS and get delta time in seconds


if __name__ == "__main__":
    main()