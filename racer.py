import pygame
import random
import sys

pygame.init()

win = pygame.display.set_mode((400, 600))
pygame.display.set_caption("Racer Game")

# настройки игрока
p = pygame.Rect(400//2 - 25, 600 - 80, 50, 80)
d = 5

# монета
c = pygame.Rect(random.randint(0, 400 - 20), -20, 20, 20)
v = 5
x = 0

font = pygame.font.SysFont("Arial", 24)

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # управление игроком
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and p.left > 0:
        p.move_ip(-d, 0)
    if keys[pygame.K_RIGHT] and p.right < 400:
        p.move_ip(d, 0)

    # управление монетой
    c.move_ip(0, v)
    if c.top > 600:
        # поставить монету на рандом
        c.topleft = (random.randint(0, 400 - 20), -20)

    # когда игрок поймал монету 
    if p.colliderect(c):
        x += 1
        c.topleft = (random.randint(0, 400 - 20), -20)

    # отрисовка кадра
    win.fill(("black"))
    pygame.draw.rect(win,"white", p)
    pygame.draw.circle(win,"yellow", c.center, 20 // 2)

    # Отображение счёта
    t = font.render(f"Coins: {x}", True, "white")
    win.blit(t, (400 - 120, 10))

    pygame.display.update()
    clock.tick(60)
