import pygame
import random

pygame.init()

width,height = 800,400
win = pygame.display.set_mode((width,height))
pygame.display.set_caption("Dino game")

dino_width, dino_height = 50,50
dino_x = 50
ground_y = height - dino_height - 20
dino_y = ground_y
dino_vel_y = 0
gravity = 0.25
jump_height = - 8
is_jumping = False

obstacle_types = [
    (20, 50, 8),
    (40, 30, 10),
    (15, 60, 12)
]

class Obstacle:
    def __init__(self, score):
        w, h, base_speed = random.choice(obstacle_types)
        self.width = w
        self.height = h
        self.speed = base_speed + (score // 5)
        self.x = width
        self.y = height - self.height - 20
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

    def update(self):
        self.x -= self.speed
        self.rect.x = self.x
        if self.x <- self.width:
            return True
        return False

    def draw(self, surface):
        pygame.draw.rect(surface, (0, 0, 0), self.rect)

score = 0
obstacle = Obstacle(score)
font = pygame.font.SysFont("Arial", 30)
game_over_font = pygame.font.SysFont("Arial", 40)
clock = pygame.time.Clock()
run = True
game_over = False

while run:
        clock.tick(30)
        win.fill((255, 255, 255))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if game_over and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    game_over = False
                    score = 0
                    dino_y = ground_y
                    is_jumping = False
                    dino_vel_y = 0
                    obstacle = Obstacle(score)

        keys = pygame.key.get_pressed()
        if not game_over:
            if not is_jumping and keys[pygame.K_SPACE]:
                is_jumping = True
                dino_vel_y = jump_height

            if is_jumping:
                dino_vel_y += gravity
                dino_y += dino_vel_y
                if dino_y >= ground_y:
                    dino_y = ground_y
                    is_jumping = False

            if obstacle.update():
                score += 1
                obstacle = Obstacle(score)

            dino_rect = pygame.Rect(dino_x, dino_y, dino_width, dino_height)
            if dino_rect.colliderect(obstacle.rect):
                game_over = True

        dino_rect = pygame.Rect(dino_x, dino_y, dino_width, dino_height)
        pygame.draw.rect(win, (0,0,0), dino_rect)
        obstacle.draw(win)

        score_text = font.render("Score: " + str(score), True, (0, 0, 0))
        win.blit(score_text, (10, 10))

        if game_over:
            over_text = game_over_font.render("GAME OVER, LOSEEER", True, (0,0))
            win.blit(over_text, (width // 2 - 260, height // 2 - 20))

    pygame.display.update()

pygame.quit()