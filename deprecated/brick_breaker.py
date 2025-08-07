import pygame
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Brick Breaker")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# Paddle properties
PADDLE_WIDTH = 100
PADDLE_HEIGHT = 20
PADDLE_COLOR = BLUE
PADDLE_SPEED = 7

# Ball properties
BALL_RADIUS = 10
BALL_COLOR = RED
BALL_SPEED = 5

# Brick properties
BRICK_WIDTH = 70
BRICK_HEIGHT = 20
BRICK_COLOR = GREEN
BRICK_ROWS = 5
BRICK_COLS = 10

# Game variables
score = 0
font = pygame.font.Font(None, 30)

# Paddle class
class Paddle(pygame.Rect):
    def __init__(self, x, y, width, height, speed, color):
        super().__init__(x, y, width, height)
        self.speed = speed
        self.color = color

    def draw(self):
        pygame.draw.rect(SCREEN, self.color, self)

    def move(self, direction):
        if direction == "left":
            self.x -= self.speed
            if self.x < 0:
                self.x = 0
        elif direction == "right":
            self.x += self.speed
            if self.x > SCREEN_WIDTH - self.width:
                self.x = SCREEN_WIDTH - self.width

# Ball class
class Ball(pygame.Rect):
    def __init__(self, x, y, radius, speed, color):
        super().__init__(x - radius, y - radius, radius * 2, radius * 2) # Adjust rect for circle
        self.radius = radius
        self.speed = speed
        self.color = color
        self.dx = random.choice([-1, 1]) * self.speed
        self.dy = -self.speed

    def draw(self):
        pygame.draw.circle(SCREEN, self.color, self.center, self.radius)

    def move(self):
        self.x += self.dx
        self.y += self.dy

        # Wall collision
        if self.left < 0 or self.right > SCREEN_WIDTH:
            self.dx *= -1
        if self.top < 0:
            self.dy *= -1

    def reset(self):
        self.x = SCREEN_WIDTH // 2 - self.radius
        self.y = SCREEN_HEIGHT // 2 - self.radius
        self.dx = random.choice([-1, 1]) * self.speed
        self.dy = -self.speed

# Brick class
class Brick(pygame.Rect):
    def __init__(self, x, y, width, height, color):
        super().__init__(x, y, width, height)
        self.color = color
        self.visible = True

    def draw(self):
        if self.visible:
            pygame.draw.rect(SCREEN, self.color, self)

# Create game objects
paddle = Paddle(SCREEN_WIDTH // 2 - PADDLE_WIDTH // 2, SCREEN_HEIGHT - PADDLE_HEIGHT - 10, PADDLE_WIDTH, PADDLE_HEIGHT, PADDLE_SPEED, PADDLE_COLOR)
ball = Ball(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, BALL_RADIUS, BALL_SPEED, BALL_COLOR)
bricks = []
for row in range(BRICK_ROWS):
    for col in range(BRICK_COLS):
        brick_x = col * (BRICK_WIDTH + 5) + 35 # Add some padding and offset
        brick_y = row * (BRICK_HEIGHT + 5) + 35
        bricks.append(Brick(brick_x, brick_y, BRICK_WIDTH, BRICK_HEIGHT, BRICK_COLOR))

# Game loop
running = True
clock = pygame.time.Clock()
FPS = 60

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        paddle.move("left")
    if keys[pygame.K_RIGHT]:
        paddle.move("right")

    ball.move()

    # Ball-paddle collision
    if ball.colliderect(paddle):
        # Simple bounce logic: reverse dy
        ball.dy *= -1
        # Add some horizontal deflection based on where the ball hits the paddle
        # This makes the game more interesting than just straight up/down bounces
        hit_pos = ball.centerx - paddle.centerx
        ball.dx = hit_pos / (PADDLE_WIDTH / 2) * ball.speed

    # Ball-brick collision
    for brick in bricks:
        if brick.visible and ball.colliderect(brick):
            brick.visible = False
            score += 10
            ball.dy *= -1 # Simple bounce
            break # Only hit one brick at a time

    # Check if ball goes below paddle (game over)
    if ball.top > SCREEN_HEIGHT:
        print("Game Over! Score:", score)
        running = False

    # Check if all bricks are destroyed (win condition)
    if all(not brick.visible for brick in bricks):
        print("You Win! Score:", score)
        running = False

    # Drawing
    SCREEN.fill(BLACK)
    paddle.draw()
    ball.draw()
    for brick in bricks:
        brick.draw()

    # Display score
    score_text = font.render(f"Score: {score}", True, WHITE)
    SCREEN.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
