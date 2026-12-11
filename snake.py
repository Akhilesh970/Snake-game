import random

import pygame

WIDTH, HEIGHT = 800, 600
CELL = 10
STEP_MS = 1000 // 15
DIRECTIONS = {
    pygame.K_UP: (0, -1), pygame.K_w: (0, -1),
    pygame.K_DOWN: (0, 1), pygame.K_s: (0, 1),
    pygame.K_LEFT: (-1, 0), pygame.K_a: (-1, 0),
    pygame.K_RIGHT: (1, 0), pygame.K_d: (1, 0),
}


def spawn_food(body):
    occupied = set(body)
    slots = [
        (x, y)
        for x in range(0, WIDTH, CELL)
        for y in range(0, HEIGHT, CELL)
        if (x, y) not in occupied
    ]
    return random.choice(slots) if slots else None


def advance(body, direction, food):
    x, y = body[-1]
    dx, dy = direction
    head = (x + dx * CELL, y + dy * CELL)
    growing = head == food
    occupied = body if growing else body[1:]
    if not (0 <= head[0] < WIDTH and 0 <= head[1] < HEIGHT) or head in occupied:
        return None, False
    return [*occupied, head], growing


def main():
    pygame.init()
    window = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Snake Game")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 40)

    def draw_text(message, y):
        text = font.render(message, True, "white")
        window.blit(text, text.get_rect(center=(WIDTH // 2, y)))

    body = []
    food = None
    score = 0
    direction = pending = (1, 0)
    state = "menu"
    next_step = 0
    menu_at = 0
    victory = False
    try:
        while True:
            now = pygame.time.get_ticks()
            if state == "finished" and now >= menu_at:
                state = "menu"
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    return
                if state == "menu" and (
                    event.type == pygame.MOUSEBUTTONDOWN
                    or (event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN)
                ):
                    body = [(80, 70), (90, 70), (100, 70)]
                    direction = pending = (1, 0)
                    score = 0
                    food = spawn_food(body)
                    next_step = now + STEP_MS
                    state = "playing"
                elif state == "playing" and event.type == pygame.KEYDOWN and event.key in DIRECTIONS:
                    turn = DIRECTIONS[event.key]
                    if turn != (-direction[0], -direction[1]):
                        pending = turn

            if state == "playing" and now >= next_step:
                direction = pending
                moved, growing = advance(body, direction, food)
                victory = False
                if moved is not None:
                    body = moved
                    if growing:
                        score += 5
                        food = spawn_food(body)
                        victory = food is None
                if moved is None or victory:
                    state = "finished"
                    menu_at = now + 3000
                next_step = now + STEP_MS

            window.fill("black")
            if state == "menu":
                draw_text("Click or press Enter to start", HEIGHT // 2)
            elif state == "finished":
                draw_text("Board cleared!" if victory else "You lost", HEIGHT // 2)
                draw_text(f"Final score: {score}", HEIGHT // 2 + 40)
            else:
                for x, y in body:
                    pygame.draw.rect(window, "yellow", (x, y, CELL, CELL))
                if food is not None:
                    pygame.draw.rect(window, "blueviolet", (*food, CELL, CELL))
                draw_text(f"Score: {score}", 30)
            pygame.display.flip()
            clock.tick(60)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
