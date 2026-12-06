import pygame
import random
import time
import math

class aim():
    
    def __init__(self, screen_res):
        self.screen_res = screen_res

def main():
    pygame.init()
    pygame.display.set_caption("Hitscan")
    clock = pygame.time.Clock()
    dt = 0 
    resolution = (1920, 1080)
    screen = pygame.display.set_mode(resolution)
    Aim = aim(resolution)
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    pygame.quit
    if __name__ == "__main__":
        main()