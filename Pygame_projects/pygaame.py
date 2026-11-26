import pygame

pygame.init()

font = pygame.font.Font('freesansbold.ttf', 20)

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 255, 0)

WIDTH = 900
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ПИНГ ПОНГ")
clock = pygame.time.Clock()
FPS = 30

score1 = 0
score2 = 0


def draw_score(screen, score1, score2):
    font = pygame.font.Font(None, 36)
    score_text = font.render(f"Player 1: {score1}    Player 2: {score2}", True, WHITE)
    screen.blit(score_text, (WIDTH // 2 - 120, 10))

class Box:
    def __init__(self, posx, posy, width, height, speed, color):
        self.posx = posx
        self.posy = posy
        self.width = width
        self.height = height
        self.speed = speed
        self.color = color

        self.boxrect = pygame.Rect(self.posx, self.posy, self.width, self.height)

    def display(self):
        self.box = pygame.draw.rect(screen, self.color, self.boxrect)

    def update(self, yfac):
        self.posy = self.posy + self.speed * yfac
        if self.posy <= 0:
            self.posy = 0
        elif self.posy + self.height >= HEIGHT:
            self.posy = HEIGHT - self.height

        self.boxrect.y = self.posy

    def displayScore(self, text, score, x, y, color):
        text = font.render(text + str(score), True, color)
        textRect = text.get_rect()
        textRect.center = (x, y)
        screen.blit(text, textRect)

    def getRect(self):
        return self.boxrect

player1 = Box(20, 250, 15, 90, 7, WHITE)
player2 = Box(865, 250, 15, 90, 7, WHITE)

INITIAL_SPEED = 5
ball = pygame.Rect(WIDTH // 2-10, HEIGHT // 2-10, 20, 20)
ball_speed_x = INITIAL_SPEED
ball_speed_y = INITIAL_SPEED


running = True
while running:
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        player1.update(-1)
    if keys[pygame.K_DOWN]:
        player1.update(1)

    if keys[pygame.K_w]:
        player2.update(-1)
    if keys[pygame.K_s]:
        player2.update(1)

    ball.x += ball_speed_x
    ball.y += ball_speed_y

    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_speed_y *= -1

    if ball.colliderect(player1.getRect()) or ball.colliderect(player2.getRect()):
        ball_speed_x *= -1.1
        ball_speed_y *= 1.1

    if ball.left <= 0:
        score2 += 1
        ball.center = (WIDTH // 2, HEIGHT // 2)
        ball_speed_x = INITIAL_SPEED
        ball_speed_y = INITIAL_SPEED

    if ball.right >= WIDTH:
        score1 += 1
        ball.center = (WIDTH //2, HEIGHT // 2)
        ball_speed_X = -INITIAL_SPEED
        ball_speed_y = -INITIAL_SPEED

    player1.display()
    player2.display()
    pygame.draw.circle(screen, WHITE, ball.center, 10)

    draw_score(screen, score1, score2)

    pygame.display.update()
    clock.tick(FPS)

pygame.quit()