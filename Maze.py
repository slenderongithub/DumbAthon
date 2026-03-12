import pygame
import random

# Initialize Pygame
pygame.init()

# Define colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
GREY = (169, 169, 169)
DARK_GREY = (100, 100, 100)
LIGHT_GREY = (220, 220, 220)

# Set the screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 800
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Maze Game with Pac-Man")

# Maze generation settings
ROWS = 31  # Must be odd for proper maze generation
COLS = 31  # Must be odd for proper maze generation
TILE_SIZE = min(SCREEN_WIDTH // COLS, SCREEN_HEIGHT // ROWS)

# Timer settings
TOTAL_TIME = 30  # Time in seconds

# Function to generate a random maze using Depth-First Search (DFS)
def generate_maze(rows, cols):
    maze = [['1' for _ in range(cols)] for _ in range(rows)]
    stack = []

    # Random starting point (must be odd)
    start_x, start_y = 1, 1
    maze[start_y][start_x] = '0'
    stack.append((start_x, start_y))

    directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]  # Up, Down, Left, Right

    while stack:
        x, y = stack[-1]
        random.shuffle(directions)
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 1 <= nx < cols - 1 and 1 <= ny < rows - 1 and maze[ny][nx] == '1':
                maze[ny][nx] = '0'
                maze[y + dy // 2][x + dx // 2] = '0'  # Break the wall
                stack.append((nx, ny))
                break
        else:
            stack.pop()

    return maze

# Generate the maze
MAZE = generate_maze(ROWS, COLS)

# Player and goal positions
player_pos = [1, 1]  # Starting position (grid coordinates)
goal_pos = [COLS - 2, ROWS - 2]  # Bottom-right corner
MAZE[goal_pos[1]][goal_pos[0]] = '0'  # Ensure goal is reachable

# Load the Pac-Man image
pacman_image = pygame.image.load("/Users/slender/Developer/Codes/Dumbathon/img/pacman.png")

# Optionally, scale the image to fit the tile size
pacman_image = pygame.transform.scale(pacman_image, (TILE_SIZE, TILE_SIZE))

# Function to draw Pac-Man (replacing the circle with the image)
def draw_pacman(x, y):
    screen.blit(pacman_image, (x * TILE_SIZE, y * TILE_SIZE))  # Draw the image at the specified position

# Check if the player hits a wall
def is_wall(x, y):
    return MAZE[y][x] == '1'

# Function to draw 3D-like walls with shading
def draw_3d_wall(x, y, tile_type):
    # Slight tilt effect for walls
    wall_x = x * TILE_SIZE
    wall_y = y * TILE_SIZE
    wall_height = TILE_SIZE

    if tile_type == '1':  # Wall tile
        # Draw the front of the wall (slightly tilted)
        pygame.draw.rect(screen, GREY, (wall_x, wall_y, TILE_SIZE, TILE_SIZE))  # Front face
        # Draw the shadowed side for 3D effect
        pygame.draw.polygon(screen, DARK_GREY, [
            (wall_x + TILE_SIZE, wall_y),
            (wall_x + TILE_SIZE + 10, wall_y + 10),
            (wall_x + TILE_SIZE + 10, wall_y + TILE_SIZE + 10),
            (wall_x + TILE_SIZE, wall_y + TILE_SIZE)
        ])  # Right side face
        pygame.draw.polygon(screen, LIGHT_GREY, [
            (wall_x, wall_y),
            (wall_x + 10, wall_y - 10),
            (wall_x + TILE_SIZE + 10, wall_y - 10),
            (wall_x + TILE_SIZE, wall_y)
        ])  # Left side face

    else:  # Empty tile
        pygame.draw.rect(screen, WHITE, (wall_x, wall_y, TILE_SIZE, TILE_SIZE), 2)

# Display sarcastic screens
def display_outro(won):
    screen.fill(BLACK)
    font = pygame.font.Font(None, 50)

    if won:
        text1 = font.render("Wow, you actually finished the game!", True, WHITE)
        text2 = font.render("Such an impressive feat...not.", True, WHITE)
        text3 = font.render("Now go and do something productive.", True, WHITE)
    else:
        text1 = font.render("Time's up! You failed miserably.", True, WHITE)
        text2 = font.render("What a surprise. Not.", True, WHITE)
        text3 = font.render("Maybe stick to simpler games next time.", True, WHITE)

    screen.blit(text1, (SCREEN_WIDTH // 2 - text1.get_width() // 2, SCREEN_HEIGHT // 3))
    screen.blit(text2, (SCREEN_WIDTH // 2 - text2.get_width() // 2, SCREEN_HEIGHT // 3 + 60))
    screen.blit(text3, (SCREEN_WIDTH // 2 - text3.get_width() // 2, SCREEN_HEIGHT // 3 + 120))
    pygame.display.flip()

    # Wait for a few seconds or until the player presses a key
    pygame.time.wait(3000)
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or event.type == pygame.KEYDOWN:
                waiting = False

# Main game loop
running = True
clock = pygame.time.Clock()
game_won = False
start_time = pygame.time.get_ticks()  # Record the start time

while running:
    screen.fill(BLACK)

    # Calculate remaining time
    elapsed_time = (pygame.time.get_ticks() - start_time) // 1000
    remaining_time = TOTAL_TIME - elapsed_time

    # End the game if time is up
    if remaining_time <= 0 and not game_won:
        display_outro(won=False)
        running = False

    # Draw the maze with subtle 3D-like walls
    for y, row in enumerate(MAZE):
        for x, col in enumerate(row):
            draw_3d_wall(x, y, col)

    # Draw the goal (with no 3D effect)
    pygame.draw.rect(screen, RED, (goal_pos[0] * TILE_SIZE, goal_pos[1] * TILE_SIZE, TILE_SIZE, TILE_SIZE))

    # Draw Pac-Man
    draw_pacman(player_pos[0], player_pos[1])

    # Display the timer
    font = pygame.font.Font(None, 40)
    timer_text = font.render(f"Time Left: {remaining_time}s", True, WHITE)
    screen.blit(timer_text, (10, 10))

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Handle user input
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and not is_wall(player_pos[0] - 1, player_pos[1]):
        player_pos[0] -= 1
    if keys[pygame.K_RIGHT] and not is_wall(player_pos[0] + 1, player_pos[1]):
        player_pos[0] += 1
    if keys[pygame.K_UP] and not is_wall(player_pos[0], player_pos[1] - 1):
        player_pos[1] -= 1
    if keys[pygame.K_DOWN] and not is_wall(player_pos[0], player_pos[1] + 1):
        player_pos[1] += 1

    # Check if the player reaches the goal
    if player_pos == goal_pos and not game_won:
        game_won = True
        display_outro(won=True)
        running = False

    # Update the display
    pygame.display.flip()

    # Set the frame rate
    clock.tick(10)

# Quit Pygame
pygame.quit()
