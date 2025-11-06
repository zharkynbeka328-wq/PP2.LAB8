import pygame, random, sys
pygame.init()

# окно
pygame.display.set_caption("Snake Game")
win = pygame.display.set_mode((600, 400))
cell_size = 20

# начальные данные
snake = [(100, 100)]
food = (200, 100)
dx, dy = cell_size, 0
speed, score = 10, 0
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 30)

# генерация новой еды
def new_food():
    return (random.randrange(0, 600, cell_size), random.randrange(0, 400, cell_size))

# основной цикл
while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            sys.exit()

    # управление стрелками
    k = pygame.key.get_pressed()
    if k[pygame.K_UP] and dy == 0: dx, dy = 0, -cell_size
    if k[pygame.K_DOWN] and dy == 0: dx, dy = 0, cell_size
    if k[pygame.K_LEFT] and dx == 0: dx, dy = -cell_size, 0
    if k[pygame.K_RIGHT] and dx == 0: dx, dy = cell_size, 0

    # движение змейки
    head = (snake[0][0] + dx, snake[0][1] + dy)

    # проверка столкновений
    if head in snake or not (0 <= head[0] < 600 and 0 <= head[1] < 400):
        sys.exit()

    snake.insert(0, head)

    # если съела еду
    if head == food:
        score += 1
        food = new_food()
        speed += 1  # ускорение
    else:
        snake.pop()

    # рисование
    win.fill("black")
    for x, y in snake:
        pygame.draw.rect(win, "green", (x, y, cell_size, cell_size))
    pygame.draw.rect(win, "red", (*food, cell_size, cell_size))
    win.blit(font.render(f"{score}", True, "white"), (10, 10))

    # обновление экрана
    pygame.display.flip()
    clock.tick(speed)
