import pygame

from snake import SIZE, Snake

CELL = 20
HEADER = 44
WIDTH = SIZE * CELL
GREENS = ((172, 211, 107), (158, 201, 94))
ARROWS = {pygame.K_UP: (0, -1), pygame.K_DOWN: (0, 1),
          pygame.K_LEFT: (-1, 0), pygame.K_RIGHT: (1, 0)}


def draw(screen, font, game):
    screen.fill((49, 84, 49))
    for row in range(SIZE):
        for col in range(SIZE):
            rect = (col * CELL, HEADER + row * CELL, CELL, CELL)
            pygame.draw.rect(screen, GREENS[(row + col) % 2], rect)

    for x, y in game.body:
        rect = (x * CELL, HEADER + y * CELL, CELL, CELL)
        pygame.draw.rect(screen, (48, 99, 210), rect, border_radius=4)

    if game.food:
        x, y = game.food
        cx = x * CELL + CELL // 2
        cy = HEADER + y * CELL + CELL // 2
        pygame.draw.circle(screen, (217, 47, 49), (cx, cy + 1), 8)
        pygame.draw.ellipse(screen, (43, 109, 50), (cx, cy - 9, 7, 4))

    label = f"Очки: {game.score}"
    if not game.alive:
        label += "     Проигрыш. R — заново"
    elif game.food is None:
        label += "     Победа! R — заново"
    screen.blit(font.render(label, True, "white"), (12, 8))
    pygame.display.flip()


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, WIDTH + HEADER))
    pygame.display.set_caption("Змейка")
    font = pygame.font.SysFont("arial", 22)
    clock = pygame.time.Clock()
    game = Snake()
    running = True
    while running:
        draw(screen, font, game)
        clock.tick(8)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r:
                    game = Snake()
                elif event.key in ARROWS:
                    game.turn(ARROWS[event.key])
        game.step()
    pygame.quit()


if __name__ == "__main__":
    main()
