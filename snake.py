import pygame
import random
import time

# Initialize pygame
pygame.init()

# Define game settings
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()

# Define colors
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)

# Snake settings
snake_size = 20  # Initial size for body
head_size_factor = 1  # Factor to control the size of the head relative to body
snake_speed = 10
snake = [(100, 100), (80, 100), (60, 100)]  # Snake body

# Apple settings
apple_size = 20  # Increased size
apple = (random.randrange(1, (width // apple_size)) * apple_size,
         random.randrange(1, (height // apple_size)) * apple_size)

# Direction settings
dx = snake_size
dy = 0

# Temporary power-up states
speed_up_timer = 0
slow_down_timer = 0

# Font settings
font = pygame.font.SysFont("Arial", 30)
title_font = pygame.font.SysFont("Arial", 50)

# Function to draw the snake face
def draw_snake_face(x, y, direction):
    """Draw a snake face at the given position."""
    # Snake face base (head)
    pygame.draw.rect(screen, GREEN, pygame.Rect(x, y, snake_size * head_size_factor, snake_size * head_size_factor))

    # Draw eyes (simple circles)
    eye_radius = 4
    if direction == 'UP':
        left_eye = (x + snake_size * head_size_factor // 3, y + snake_size * head_size_factor // 3)
        right_eye = (x + 2 * snake_size * head_size_factor // 3, y + snake_size * head_size_factor // 3)
    elif direction == 'DOWN':
        left_eye = (x + snake_size * head_size_factor // 3, y + 2 * snake_size * head_size_factor // 3)
        right_eye = (x + 2 * snake_size * head_size_factor // 3, y + 2 * snake_size * head_size_factor // 3)
    elif direction == 'LEFT':
        left_eye = (x + snake_size * head_size_factor // 4, y + snake_size * head_size_factor // 3)
        right_eye = (x + 3 * snake_size * head_size_factor // 4, y + snake_size * head_size_factor // 3)
    else:  # direction == 'RIGHT'
        left_eye = (x + snake_size * head_size_factor // 4, y + snake_size * head_size_factor // 3)
        right_eye = (x + 3 * snake_size * head_size_factor // 4, y + snake_size * head_size_factor // 3)

    # Drawing eyes
    pygame.draw.circle(screen, WHITE, left_eye, eye_radius)
    pygame.draw.circle(screen, WHITE, right_eye, eye_radius)

    # Draw mouth (simple line or arc)
    mouth_start = (x + snake_size * head_size_factor // 4, y + 2 * snake_size * head_size_factor // 3)
    mouth_end = (x + 3 * snake_size * head_size_factor // 4, y + 2 * snake_size * head_size_factor // 3)
    pygame.draw.line(screen, BLACK, mouth_start, mouth_end, 3)

# Function to draw the snake
def draw_snake(snake, direction):
    # Draw the snake's head with face
    head_x, head_y = snake[0]
    draw_snake_face(head_x, head_y, direction)
    
    # Draw the rest of the snake as rectangles
    for part in snake[1:]:
        pygame.draw.rect(screen, GREEN, pygame.Rect(part[0], part[1], snake_size, snake_size))

# Function to draw the apple
def draw_apple(apple):
    pygame.draw.rect(screen, RED, pygame.Rect(apple[0], apple[1], apple_size, apple_size))

# Function to display title screen
def display_title_screen():
    screen.fill(BLACK)
    
    # Display sarcastic title
    title_text = title_font.render("Wow, you're playing Snake!", True, WHITE)
    subtitle_text = font.render("How original. Press any key to start.", True, WHITE)
    
    screen.blit(title_text, (width // 4, height // 4))
    screen.blit(subtitle_text, (width // 5, height // 2))

    pygame.display.update()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                waiting = False
                return

# Main game loop
def game_loop():
    global snake, apple, snake_speed, snake_size, dx, dy, speed_up_timer, slow_down_timer, head_size_factor
    score = 0
    game_over = False
    direction = 'RIGHT'  # Initial direction

    while not game_over:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and dx == 0:
                    dx = -snake_size
                    dy = 0
                    direction = 'LEFT'
                elif event.key == pygame.K_RIGHT and dx == 0:
                    dx = snake_size
                    dy = 0
                    direction = 'RIGHT'
                elif event.key == pygame.K_UP and dy == 0:
                    dy = -snake_size
                    dx = 0
                    direction = 'UP'
                elif event.key == pygame.K_DOWN and dy == 0:
                    dy = snake_size
                    dx = 0
                    direction = 'DOWN'

        # Handle temporary speed-ups and slow-downs
        if speed_up_timer > 0:
            speed_up_timer -= 1
            if speed_up_timer == 0:
                snake_speed -= 5  # Reset to normal speed
        if slow_down_timer > 0:
            slow_down_timer -= 1
            if slow_down_timer == 0:
                snake_speed += 5  # Reset to normal speed

        # Move the snake
        head_x, head_y = snake[0]
        new_head = (head_x + dx, head_y + dy)
        snake = [new_head] + snake[:-1]

        # Check if snake eats apple (with small margin)
        if (apple[0] <= new_head[0] < apple[0] + apple_size and
            apple[1] <= new_head[1] < apple[1] + apple_size):
            score += 1
            snake.append(snake[-1])  # Add new part to the snake

            # Random effect after eating an apple
            effect = random.choice([1, 2, 3, 4])
            if effect == 1:  # Snake gets bigger permanently
                snake_size += 5
                head_size_factor += 0.2  # Keep head proportionate
            elif effect == 2:  # Snake gets smaller permanently
                if snake_size > 5:
                    snake_size -= 5
                    head_size_factor -= 0.2  # Keep head proportionate
            elif effect == 3:  # Snake gets faster temporarily
                snake_speed += 5
                speed_up_timer = 50  # Temporary speed-up duration
            elif effect == 4:  # Snake gets slower temporarily
                snake_speed -= 5
                slow_down_timer = 50  # Temporary slow-down duration

            # Generate new apple
            apple = (random.randrange(1, (width // apple_size)) * apple_size,
                     random.randrange(1, (height // apple_size)) * apple_size)

        # Check for collisions with boundaries or self
        if (new_head[0] < 0 or new_head[0] >= width or
            new_head[1] < 0 or new_head[1] >= height or
            new_head in snake[1:]):
            game_over = True

        # Fill screen and draw elements
        screen.fill(BLACK)
        draw_snake(snake, direction)
        draw_apple(apple)

        pygame.display.update()
        clock.tick(snake_speed)

    # End of the game
    pygame.quit()
    quit()

# Run the game
display_title_screen()  # Show sarcastic title screen
game_loop()  # Start the game loop
