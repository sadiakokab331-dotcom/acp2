import sys
import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Loading your specific file
player_image = pygame.image.load("0hero.png").convert_alpha()
player_image = pygame.transform.scale(player_image, (100, 100))

player_rect = player_image.get_rect(center=(400, 300))
target_rect = pygame.Rect(100, 100, 40, 40)

DARK_BG = (30, 30, 60)
RED = (255, 50, 50)

score = 0
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_rect.x > 0: player_rect.x -= 8
    if keys[pygame.K_RIGHT] and player_rect.x < WIDTH - 100: player_rect.x += 8
    if keys[pygame.K_UP] and player_rect.y > 0: player_rect.y -= 8
    if keys[pygame.K_DOWN] and player_rect.y < HEIGHT - 100: player_rect.y += 8

    if player_rect.colliderect(target_rect):
        score += 1
        target_rect.x = random.randint(0, WIDTH - 40)
        target_rect.y = random.randint(0, HEIGHT - 40)

    screen.fill(DARK_BG)
    
    screen.blit(player_image, player_rect)
    pygame.draw.rect(screen, RED, target_rect)
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()