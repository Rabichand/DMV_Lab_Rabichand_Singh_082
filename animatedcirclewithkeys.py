import pygame
import sys

# Initialize pygame
pygame.init()

# Screen setup
width, height = 800, 500
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Animated Circle with Controls")

clock = pygame.time.Clock()

# Circle properties
x = 50
y = height // 2
radius = 30
speed = 5       # movement speed
fps = 30        # frame rate

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

while True:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

            # Speed control (FPS)
            if event.key == pygame.K_UP:
                fps += 5
            if event.key == pygame.K_DOWN:
                fps = max(5, fps - 5)

            # Size control
            if event.key == pygame.K_RIGHT:
                radius += 5
            if event.key == pygame.K_LEFT:
                radius = max(5, radius - 5)

    # Move circle horizontally
    x += speed

    # Reset position when it goes off screen
    if x - radius > width:
        x = -radius

    # Draw circle
    pygame.draw.circle(screen, BLUE, (x, y), radius)

    # Display info
    font = pygame.font.SysFont(None, 30)
    info = font.render(f"FPS: {fps}  Radius: {radius}", True, (0, 0, 0))
    screen.blit(info, (10, 10))

    pygame.display.flip()
    clock.tick(fps)