import pygame
import random
import time
import math

class Target():
    
    def __init__(self, x, y):
        self.max_size = 30
        self.color = "red"
        self.second_color  = "white"

        self.x = x
        self.y = y
        self.size = self.max_size

    def draw(self, screen):
        pygame.draw.circle(screen, self.color,
                           (self.x, self.y), self.size)

        pygame.draw.circle(screen, self.second_color,
                           (self.x, self.y), self.size * 0.8)

        pygame.draw.circle(screen, self.color,
                           (self.x, self.y), self.size * 0.6)

        pygame.draw.circle(screen, self.second_color,
                           (self.x, self.y), self.size * 0.4)


def main():
    pygame.init()
    pygame.display.set_caption("Hitscan")

    resolution = (1920, 1080)
    screen = pygame.display.set_mode(resolution)

    max_targets = 4
    target_padding = 30
    targets = []

    while len(targets) < max_targets:
        x = random.randint(target_padding, resolution[0] - target_padding)
        y = random.randint(target_padding, resolution[1] - target_padding)
        targets.append(Target(x, y))

    running = True
    while running:
# Event Loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

# Rander and Display
        screen.fill((0, 0, 0))
        for target in targets:
            target.draw(screen)

        pygame.display.flip()
    
    pygame.quit()

if __name__ == "__main__":
    main()