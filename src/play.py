import pygame
import loader
from tiles import COLORS, EMPTY, SOLID_INTS

TILE = 32
WIDTH, HEIGHT = 1280, 448
CAMERA_OFFSET = WIDTH // 3

# Load one level into a numpy grid
grid = loader.load_level(loader.MARIO_DIR / "mario-1-1.txt")
rows, cols = grid.shape
print(f"loaded level: {rows} rows x {cols} cols")

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Level Viewer")
clock = pygame.time.Clock()
font = pygame.font.SysFont("consolas", 18)

camera_x = 0        # leftmost visible pixel
SCROLL_SPEED = 12   # pixels per frame

running = True

PLAYER_W, PLAYER_H = 24, 48
player_x = 3 * TILE
player_y = 10 * TILE
player_vy = 0.0
PLAYER_SPEED = 4
GRAVITY = 0.8
MAX_FALL = 16

def solid_at(px, py):
        """Is the tile containing world pixel (px, py) solid?"""
        col = int(px) // TILE
        row = int(py) // TILE
        if col < 0 or col >= cols or row < 0 or row >= rows:
            return False
        return grid[row, col] in SOLID_INTS

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT]:
        player_x += PLAYER_SPEED
    if keys[pygame.K_LEFT]:
        player_x -= PLAYER_SPEED

    player_vy += GRAVITY
    if player_vy > MAX_FALL:
        player_vy = MAX_FALL
    player_y += player_vy
    on_ground = False

    if player_vy > 0:
        # falling - check the two bottom corners
        feet = player_y + PLAYER_H
        if solid_at(player_x, feet) or solid_at(player_x + PLAYER_W - 1, feet):
            player_y = (int(feet) // TILE) * TILE - PLAYER_H
            player_vy = 0
            on_ground = True

    elif player_vy < 0:
        # rising - check the two top corners
        head = player_y
        if solid_at(player_x, head) or solid_at(player_x + PLAYER_W - 1, head):
            player_y = (int(head) // TILE + 1) * TILE
            player_vy = 0

    camera_x = player_x - CAMERA_OFFSET
    max_x = cols * TILE - WIDTH
    camera_x = max(0, min(camera_x, max_x))

    screen.fill((110, 170, 255))

    # Draw every tile in the grid
    first_col = camera_x // TILE
    last_col = min((camera_x + WIDTH) // TILE + 1, cols)

    for row in range(rows):
        for col in range(first_col, last_col):
            value = grid[row, col]
            if value == EMPTY:
                continue
            x = col * TILE - camera_x
            pygame.draw.rect(screen, COLORS[value], (x, row * TILE, TILE, TILE))

    pygame.draw.rect(
        screen,
        (255, 80, 200),
        (player_x - camera_x, player_y, PLAYER_W, PLAYER_H),
    )

    info = f"player {player_x:.0f},{player_y:.0f}  vy {player_vy:.1f}  cam {camera_x}  fps {clock.get_fps():.0f}"
    label = font.render(info, True, (255, 255, 255), (0, 0, 0))
    screen.blit(label, (8, 8))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()