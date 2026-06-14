import pygame
import random

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("THE BEST UNDERWATER ARCADE SHOOTER GAME TO EXIST!!")

background = pygame.image.load("sea.jpg").convert()
background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))

pygame.mixer.init()
pygame.mixer.music.load("background_music.mp3")
pygame.mixer.music.play(-1)  # -1 loops forever
pygame.mixer.music.set_volume(0.5)

clock = pygame.time.Clock()
FPS = 60

background_x1 = 0
background_x2 = SCREEN_WIDTH

scroll_speed = 3

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)

font = pygame.font.SysFont("Impact", 35)

player_size = 100
player_speed = 10

enemy_size = 110
enemy_speed = 4

player_img = pygame.image.load("sub.png").convert_alpha()
player_img = pygame.transform.scale(player_img, (player_size, player_size))

enemy_img = pygame.image.load("enemy.png").convert_alpha()
enemy_img = pygame.transform.scale(enemy_img, (enemy_size, enemy_size))

player_rect = pygame.Rect(100,SCREEN_HEIGHT // 2,player_size,player_size)

player_lives = 3
player_alive = True

player_bullets = []
bullet_width = 10
bullet_height = 4
bullet_speed = 10

enemies = []

for i in range(3):

    enemy_rect = (pygame.Rect(random.randint(SCREEN_WIDTH, SCREEN_WIDTH + 400),random.randint(50, SCREEN_HEIGHT - 50),enemy_size,enemy_size))

    enemies.append(enemy_rect)

enemy_bullets = []
enemy_bullet_speed = 10

enemy_shoot_timer = 0
enemy_shoot_delay = 65


score = 0

coin_size = 20
coin_speed = 4

coins = []

for i in range(5):

    coin = (pygame.Rect
    (random.randint(SCREEN_WIDTH, SCREEN_WIDTH + 800),
    random.randint(50, SCREEN_HEIGHT - 50),
    coin_size,coin_size))
    coins.append(coin)


explosions = []


running = True

while running:

    clock.tick(FPS)


    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False


        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE and player_alive:

                bullet = (pygame.Rect
                (player_rect.right,
                player_rect.centery,
                bullet_width,bullet_height))
                player_bullets.append(bullet)


    keys = pygame.key.get_pressed()

    if player_alive:

        if keys[pygame.K_UP] and player_rect.top > 0:
            player_rect.y -= player_speed

        if keys[pygame.K_DOWN] and player_rect.bottom < SCREEN_HEIGHT:
            player_rect.y += player_speed

        if keys[pygame.K_LEFT] and player_rect.left > 0:
            player_rect.x -= player_speed

        if keys[pygame.K_RIGHT] and player_rect.right < SCREEN_WIDTH:
            player_rect.x += player_speed


    background_x1 -= scroll_speed
    background_x2 -= scroll_speed

    if background_x1 <= -SCREEN_WIDTH:
        background_x1 = SCREEN_WIDTH

    if background_x2 <= -SCREEN_WIDTH:
        background_x2 = SCREEN_WIDTH


    for bullet in player_bullets[:]:

        bullet.x += bullet_speed

        if bullet.x > SCREEN_WIDTH:
            player_bullets.remove(bullet)


    for enemy in enemies:

        enemy.x -= enemy_speed

        if enemy.right < 0:

            enemy.x = random.randint(SCREEN_WIDTH, SCREEN_WIDTH + 300)
            enemy.y = random.randint(50, SCREEN_HEIGHT - 50)

    for coin in coins:

        coin.x -= coin_speed

        if coin.right < 0:
            coin.x = random.randint(SCREEN_WIDTH, SCREEN_WIDTH + 500)
            coin.y = random.randint(50, SCREEN_HEIGHT - 50)

    enemy_shoot_timer += 1

    if enemy_shoot_timer >= enemy_shoot_delay:

        enemy_shoot_timer = 0

        for enemy in enemies:

            enemy_bullet = pygame.Rect(enemy.left,enemy.centery,bullet_width,bullet_height)
            enemy_bullets.append(enemy_bullet)

    for bullet in enemy_bullets[:]:

        bullet.x -= enemy_bullet_speed

        if bullet.right < 0:
            enemy_bullets.remove(bullet)


    for bullet in player_bullets[:]:

        for enemy in enemies[:]:

            if bullet.colliderect(enemy):

                if bullet in player_bullets:
                    player_bullets.remove(bullet)

                explosions.append([enemy.centerx,enemy.centery,30])

                score += 1

                enemy.x = random.randint(SCREEN_WIDTH, SCREEN_WIDTH + 300)
                enemy.y = random.randint(50, SCREEN_HEIGHT - 50)


    if player_alive:

        for bullet in enemy_bullets[:]:

            if bullet.colliderect(player_rect):

                enemy_bullets.remove(bullet)

                player_lives -= 1

                print("Player hit!")

                explosions.append([player_rect.centerx,player_rect.centery,40])

                if player_lives <= 0:
                    player_alive = False

    if player_alive:

        for enemy in enemies:

            if enemy.colliderect(player_rect):

                player_lives = 0
                player_alive = False

    if player_alive:

        for coin in coins:

            if player_rect.colliderect(coin):

                score += 5

                coin.x = random.randint(SCREEN_WIDTH, SCREEN_WIDTH + 500)
                coin.y = random.randint(50, SCREEN_HEIGHT - 50)

        screen.blit(background, (background_x1, 0))
        screen.blit(background, (background_x2, 0))


    if player_alive:
        screen.blit(player_img, player_rect)

    for enemy in enemies:
        screen.blit(enemy_img, enemy)

    for coin in coins:
        pygame.draw.circle(screen,YELLOW,(coin.centerx, coin.centery),coin_size // 2)

    for bullet in player_bullets:
        pygame.draw.rect(screen, YELLOW, bullet)

    for bullet in enemy_bullets:
        pygame.draw.rect(screen, GREEN, bullet)


    lives_text = font.render(f"Lives: {player_lives}", True, RED)
    score_text = font.render(f"Score: {score}", True, BLACK )

    screen.blit(lives_text, (20, 20))
    screen.blit(score_text, (20, 60))

    if not player_alive:

        game_over_text = font.render("GAME OVER",True,RED)

        restart_text = font.render("Close tab to reload game",True,WHITE)

        screen.blit(game_over_text,(SCREEN_WIDTH // 2 - 120, SCREEN_HEIGHT // 2 + 60))

        screen.blit(restart_text,(SCREEN_WIDTH // 2 - 170, SCREEN_HEIGHT // 2 + 10))

    pygame.display.flip()

pygame.quit()