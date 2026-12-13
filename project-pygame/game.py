"""
Coin Rush
Collect falling coins and avoid falling obstacles!
"""

import random
import pygame

# ---------- Setup ----------
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Coin Rush")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 80)

# Colours (R, G, B)
BG = (24, 26, 38)
WHITE = (255, 255, 255)
PLAYER_COLOR = (80, 200, 255)
GOLD = (255, 210, 0)

PLAYER_SPEED = 7


def reset_game():
    """Set every game variable back to its starting value."""
    global player, score, coin, obstacle

    player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 80, 50, 50)
    score = 0

    # Create coin and obstacle
    coin = pygame.Rect(random.randint(0, WIDTH - 25), 0, 25, 25)
    obstacle = pygame.Rect(random.randint(0, WIDTH - 40), -100, 40, 40)


def draw_text(text, the_font, color, center_y):
    """Draw text centred horizontally."""
    surface = the_font.render(text, True, color)
    screen.blit(surface, surface.get_rect(center=(WIDTH // 2, center_y)))


reset_game()
state = "start"
running = True

# ---------- Game loop ----------
while running:

    # ===== 1. EVENTS =====
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if state in ("start", "game_over"):
                reset_game()
                state = "playing"

        # Press Q to test the game-over screen
        if event.type == pygame.KEYDOWN and event.key == pygame.K_q and state == "playing":
            state = "game_over"

    # ===== 2. UPDATE =====
    if state == "playing":

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player.x -= PLAYER_SPEED

        if keys[pygame.K_RIGHT]:
            player.x += PLAYER_SPEED

        if keys[pygame.K_UP]:
            player.y -= PLAYER_SPEED

        if keys[pygame.K_DOWN]:
            player.y += PLAYER_SPEED

        player.clamp_ip(screen.get_rect())

        # Move falling objects
        coin.y += 5
        obstacle.y += 6

        # Reset coin when it reaches the bottom
        if coin.y > HEIGHT:
            coin.x = random.randint(0, WIDTH - 25)
            coin.y = 0

        # Reset obstacle when it reaches the bottom
        if obstacle.y > HEIGHT:
            obstacle.x = random.randint(0, WIDTH - 40)
            obstacle.y = -100

        # Check coin collision
        if player.colliderect(coin):
            score += 1
            coin.x = random.randint(0, WIDTH - 25)
            coin.y = 0

        # Check obstacle collision
        if player.colliderect(obstacle):
            state = "game_over"

    # ===== 3. DRAW =====
    screen.fill(BG)

    if state == "start":
        draw_text("COIN RUSH", big_font, GOLD, 230)
        draw_text("Arrow keys to move", font, WHITE, 320)
        draw_text("Collect coins and avoid obstacles!", font, WHITE, 355)
        draw_text("Press SPACE to start", font, WHITE, 400)

    elif state == "playing":

        # Draw player
        pygame.draw.rect(screen, PLAYER_COLOR, player, border_radius=8)

        # Draw coin
        pygame.draw.ellipse(screen, GOLD, coin)

        # Draw obstacle
        pygame.draw.rect(screen, (255, 70, 70), obstacle, border_radius=5)

        # Display score
        screen.blit(font.render(f"Score: {score}", True, WHITE), (10, 10))

    else:  # game_over
        draw_text("GAME OVER", big_font, (255, 90, 90), 230)
        draw_text(f"Score: {score}", font, WHITE, 320)
        draw_text("Press SPACE to play again", font, WHITE, 370)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()