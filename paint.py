import pygame, sys
pygame.init()

w, h = 800, 600
scr = pygame.display.set_mode((w, h))
pygame.display.set_caption("Paint")

clk = pygame.time.Clock()
fnt = pygame.font.SysFont("Arial", 20)

tool = "brush"
col = "red"
size = 6
draws = []  # сохраняем все нарисованные элементы
start = None

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_b: tool = "brush"
            if e.key == pygame.K_e: tool = "eraser"
            if e.key == pygame.K_r: tool = "rect"
            if e.key == pygame.K_c: tool = "circle"
            if e.key == pygame.K_1: col = "red"
            if e.key == pygame.K_2: col = "green"
            if e.key == pygame.K_3: col = "blue"

        if e.type == pygame.MOUSEBUTTONDOWN:
            start = e.pos
        if e.type == pygame.MOUSEBUTTONUP:
            end = e.pos
            if tool == "rect":
                rect = pygame.Rect(start, (end[0]-start[0], end[1]-start[1]))
                draws.append(("rect", col, rect))
            elif tool == "circle":
                r = int(((end[0]-start[0])**2 + (end[1]-start[1])**2)**0.5)
                draws.append(("circle", col, start, r))
            start = None

    # если рисуем кистью или ластиком
    if pygame.mouse.get_pressed()[0]:
        pos = pygame.mouse.get_pos()
        if tool == "brush":
            draws.append(("dot", col, pos))
        elif tool == "eraser":
            draws.append(("dot", "white", pos))

    # перерисовка экрана каждый кадр
    scr.fill("white")
    for d in draws:
        if d[0] == "dot": pygame.draw.circle(scr, d[1], d[2], size)
        elif d[0] == "rect": pygame.draw.rect(scr, d[1], d[2], 2)
        elif d[0] == "circle": pygame.draw.circle(scr, d[1], d[2], d[3], 2)

    # текст сверху
    txt = fnt.render(f"Tool: {tool}", True, "black")
    scr.blit(txt, (10, 5))

    pygame.display.update()
    clk.tick(60)
