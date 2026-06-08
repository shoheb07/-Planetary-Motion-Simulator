import pygame
import math

pygame.init()

WIDTH, HEIGHT = 1000, 800

screen = pygame.display.set_mode(
    (WIDTH, HEIGHT)
)

pygame.display.set_caption(
    "Planetary Motion Simulator"
)

clock = pygame.time.Clock()

# Colors
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
BLUE = (100, 149, 237)

# Scaled Gravitational Constant
G = 0.5

# Sun
sun_x = WIDTH // 2
sun_y = HEIGHT // 2
sun_mass = 10000

# Planet
planet_x = sun_x + 250
planet_y = sun_y

planet_vx = 0
planet_vy = -4.5

planet_mass = 10

orbit_points = []

running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # Distance from Sun
    dx = sun_x - planet_x
    dy = sun_y - planet_y

    distance = math.sqrt(
        dx**2 + dy**2
    )

    # Gravity Force
    force = (
        G *
        sun_mass *
        planet_mass
    ) / (distance**2)

    # Acceleration
    ax = force * dx / distance / planet_mass
    ay = force * dy / distance / planet_mass

    # Update Velocity
    planet_vx += ax
    planet_vy += ay

    # Update Position
    planet_x += planet_vx
    planet_y += planet_vy

    orbit_points.append(
        (
            int(planet_x),
            int(planet_y)
        )
    )

    screen.fill(BLACK)

    # Draw Orbit Trail
    if len(orbit_points) > 1:

        pygame.draw.lines(
            screen,
            BLUE,
            False,
            orbit_points,
            2
        )

    # Draw Sun
    pygame.draw.circle(
        screen,
        YELLOW,
        (sun_x, sun_y),
        30
    )

    # Draw Planet
    pygame.draw.circle(
        screen,
        BLUE,
        (
            int(planet_x),
            int(planet_y)
        ),
        10
    )

    pygame.display.update()

pygame.quit()
