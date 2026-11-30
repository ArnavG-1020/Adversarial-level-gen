import pygame
import loader
from tiles import COLORS, EMPTY, SOLID_INTS, CHAR_TO_INT

from physics import (TILE, GRAVITY, JUMP_SPEED, PLAYER_SPEED, MAX_FALL,
                     STOMP_BOUNCE, PLAYER_W, PLAYER_H,
                     ENEMY_W, ENEMY_H, ENEMY_SPEED)

WIDTH, HEIGHT = 1280, 448
CAMERA_OFFSET = WIDTH // 3


# Load one level into a numpy grid
grid = loader.load_level(loader.MARIO_DIR / "mario-8-1.txt")

ENEMY_TILE = CHAR_TO_INT["E"]
level_grid = grid.copy()          # pristine copy, keeps the E tiles

rows, cols = grid.shape
print(f"loaded level: {rows} rows x {cols} cols")

def spawn_enemies():
    found = []
    for row in range(rows):
        for col in range(cols):
            if level_grid[row, col] == ENEMY_TILE:
                found.append({
                    "x": float(col * TILE),
                    "y": float(row * TILE + TILE - ENEMY_H),
                    "dir": -1,
                    "alive": True,
                })
    return found

enemies = spawn_enemies()
grid[grid == ENEMY_TILE] = EMPTY

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Level Viewer")
clock = pygame.time.Clock()
font = pygame.font.SysFont("consolas", 18)

camera_x = 0        # leftmost visible pixel

running = True

SPAWN_X = 3 * TILE
SPAWN_Y = 10 * TILE
player_x = SPAWN_X
player_y = SPAWN_Y
player_vy = 0.0
on_ground = False
deaths = 0
won = False


def solid_at(px, py):
    """Is the tile containing world pixel (px, py) solid?"""
    col = int(px) // TILE
    row = int(py) // TILE
    if col < 0 or col >= cols or row < 0 or row >= rows:
        return False
    return grid[row, col] in SOLID_INTS

def respawn():
    global player_x, player_y, player_vy, on_ground, won, enemies, grid
    player_x = SPAWN_X
    player_y = SPAWN_Y
    player_vy = 0.0
    on_ground = False
    won = False
    grid = level_grid.copy()
    grid[grid == ENEMY_TILE] = EMPTY
    enemies = spawn_enemies()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_r:
                respawn()
            elif event.key == pygame.K_SPACE and on_ground:
                player_vy = JUMP_SPEED

    keys = pygame.key.get_pressed()
    dx = 0
    if keys[pygame.K_RIGHT]:
        dx += PLAYER_SPEED
    if keys[pygame.K_LEFT]:
        dx -= PLAYER_SPEED

    player_x += dx

    if dx > 0:
        right = player_x + PLAYER_W
        if (solid_at(right, player_y)
                or solid_at(right, player_y + PLAYER_H // 2)
                or solid_at(right, player_y + PLAYER_H - 1)):
            player_x = (int(right) // TILE) * TILE - PLAYER_W

    elif dx < 0:
        left = player_x
        if (solid_at(left, player_y)
                or solid_at(left, player_y + PLAYER_H // 2)
                or solid_at(left, player_y + PLAYER_H - 1)):
            player_x = (int(left) // TILE + 1) * TILE

    player_vy += GRAVITY
    if player_vy > MAX_FALL:
        player_vy = MAX_FALL
    player_y += player_vy
    on_ground = False

    #Vertical Collision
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

    #Patrol movement of enemies
    for e in enemies:
        if not e["alive"]:
            continue

        e["x"] += e["dir"] * ENEMY_SPEED

        feet = e["y"] + ENEMY_H
        ahead = e["x"] if e["dir"] < 0 else e["x"] + ENEMY_W - 1

        hit_wall = solid_at(ahead, e["y"] + ENEMY_H // 2)
        no_floor = not solid_at(ahead, feet + 1)

        if hit_wall or no_floor:
            e["x"] -= e["dir"] * ENEMY_SPEED
            e["dir"] *= -1

    #Contact kills and stomping
    for e in enemies:
        if not e["alive"]:
            continue

        overlap = (
            player_x < e["x"] + ENEMY_W
            and player_x + PLAYER_W > e["x"]
            and player_y < e["y"] + ENEMY_H
            and player_y + PLAYER_H > e["y"]
        )

        if not overlap:
            continue

        falling = player_vy > 0
        above = player_y + PLAYER_H - player_vy <= e["y"] + ENEMY_H // 2

        if falling and above:
            e["alive"] = False
            player_vy = STOMP_BOUNCE
        else:
            deaths += 1
            respawn()
            break

    if player_y > rows * TILE:
        deaths += 1
        respawn()

    if player_x + PLAYER_W >= cols * TILE - TILE:
        won = True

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

    for e in enemies:
        if not e["alive"]:
            continue
        pygame.draw.rect(
            screen, (220, 50, 50),
            (e["x"] - camera_x, e["y"], ENEMY_W, ENEMY_H),
        )

    pygame.draw.rect(
        screen,
        (255, 80, 200),
        (player_x - camera_x, player_y, PLAYER_W, PLAYER_H),
    )

    status = "WON" if won else f"deaths {deaths}"
    info = f"player {player_x:.0f},{player_y:.0f}  vy {player_vy:.1f}  ground {on_ground}  {status}  fps {clock.get_fps():.0f}"
    label = font.render(info, True, (255, 255, 255), (0, 0, 0))
    screen.blit(label, (8, 8))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()