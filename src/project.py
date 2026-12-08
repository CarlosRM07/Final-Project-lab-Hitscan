import pygame
import random
import time
import math
import os

class Target():
    
    def __init__(self, x, y):
        self.max_size = 30
        self.color = "red"
        self.second_color  = "white"
        image_path = os.path.join(
            os.path.dirname(__file__), "Hitscan_Targets.png"
        )

        self.image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(self.image, (80, 80))
        
        self.x = x
        self.y = y
        self.size = self.max_size

    def collide(self, x, y):
        dis = math.sqrt((x - self.x)**2 + (y - self.y)**2)
        return dis <= self.size

    def draw(self, screen):
        pygame.draw.circle(screen, self.color,
                           (self.x, self.y), self.size)

        pygame.draw.circle(screen, self.second_color,
                           (self.x, self.y), self.size * 0.8)

        pygame.draw.circle(screen, self.color,
                           (self.x, self.y), self.size * 0.6)

        pygame.draw.circle(screen, self.second_color,
                           (self.x, self.y), self.size * 0.4)

class Aim():
    def __init__(self, screen_res):
        self.screen_res = screen_res
        self.max_targets = 4
        self.target_padding = 30
        self.targets = []        
        self.hud_height = 80

        while len(self.targets) < self.max_targets:
            x = random.randint(
                self.target_padding, self.screen_res[0] - self.target_padding)
            y = random.randint(
                self.hud_height + self.target_padding, 
                self.screen_res[1] - self.target_padding)
            self.targets.append(Target(x, y))
    
    def spawn_targets(self):
        x = random.randint(
            self.target_padding,
            self.screen_res[0] - self.target_padding
        )
        y = random.randint(
            self.hud_height + self.target_padding, 
            self.screen_res[1] - self.target_padding
        )

        self.targets.append(Target(x, y))

    def click(self, x, y ):
        for target in self.targets:
            if target.collide(x, y):
                self.targets.remove(target)
                self.spawn_targets()
                return True 

        return False

    def draw(self, screen):
        for target in self.targets:
            target.draw(screen)

class Score():
    def __init__(self):
        self.score = 0
        self.shots = 0
        self.accuracy = 0
        self.font = pygame.font.Font("fonts/BlackOpsOne-Regular.ttf", 36)

    def shot(self):
        self.shots += 1

    def add_score(self):
        self.score += 1

    def calculate_accuracy(self):
        if self.shots > 0:
            self.accuracy = (self.score / self.shots) * 100

    def draw(self, screen):
        score_text = self.font.render(
            f"Score: {self.score}", True, (255, 255, 255)
        )

        accuracy_text = self.font.render(
            f"Accuracy: {int(self.accuracy)}%", True, (255, 255, 255)
        )

        screen.blit(accuracy_text, (1600, 20))
        screen.blit(score_text, (30, 20))

class Time():
    def __init__(self, duration):
        self.duration = duration
        self.start_time = time.time()
        self.remaining = duration
        self.font = pygame.font.Font("fonts/BlackOpsOne-Regular.ttf", 36)

    def update(self):
        elapsed = time.time() - self.start_time
        self.remaining = max(0, self.duration - elapsed)

    def draw(self, screen):
        time_text = self.font.render(
            f"time: {round(self.remaining)}", True, (255, 255, 255)
        )

        screen.blit(time_text, (850, 20))

def main():
    pygame.init()
    pygame.display.set_caption("Hitscan")
    pygame.mouse.set_cursor(pygame.cursors.broken_x)

    resolution = (1920, 1080)
    screen = pygame.display.set_mode(resolution)
    aim = Aim(resolution)
    score = Score()
    game_time = Time(60)

    game_over = False

    restart_button = pygame.Rect(810, 700, 300, 80)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                x, y = pygame.mouse.get_pos()

                if game_over:
                    if restart_button.collidepoint(x, y):
                        game_over = False
                        aim = Aim(resolution)
                        score = Score()
                        game_time = Time(60)
                
                else: 
                    score.shot()
                    if aim.click(x, y):
                        score.add_score()
                    score.calculate_accuracy()
        
        game_time.update()
        if game_time.remaining <= 0:
            game_over = True 


        screen.fill((0, 0, 0))
        if not game_over:
            hud_height = 80
            hud_color = (114, 47, 55)
            pygame.draw.rect(screen, hud_color, (0, 0, resolution[0], hud_height))
            aim.draw(screen)
            score.draw(screen)
            game_time.draw(screen)
        
        else:
            pygame.draw.rect(screen, (114, 47, 55), restart_button)
            
            game_over_font = pygame.font.Font("fonts/BlackOpsOne-Regular.ttf", 100)
            result_font = pygame.font.Font("fonts/BlackOpsOne-Regular.ttf", 45)
            restart_font = pygame.font.Font("fonts/BlackOpsOne-Regular.ttf", 40)
            
            game_over_text = game_over_font.render(
            "GAME OVER", True, (255, 255, 255)
            )
            final_score_text = result_font.render(
            f"Final Score: {score.score}", True, (255, 255, 255)
            )
            finall_accuracy_text = result_font.render(
            f"Final Accuracy: {round(score.accuracy)}%", True, (255, 255, 255)
            )
            restart_text = restart_font.render(
            "RESTART", True, (255, 255, 255)
            )
            screen.blit(restart_text, (865, 715))
            screen.blit(final_score_text, (750, 500))
            screen.blit(finall_accuracy_text, (750, 570))
            screen.blit(game_over_text, (650,350))

        pygame.display.flip()
    pygame.quit()

if __name__ == "__main__":
    main()