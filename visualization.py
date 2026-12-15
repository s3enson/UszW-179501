import pygame
from maze import WALL, GOAL, TRAP, BATTERY

CELL_SIZE = 70
PANEL_HEIGHT = 150
FPS = 5

# Kolory
WHITE = (240, 240, 240)
BLACK = (30, 30, 30)
GRAY = (180, 180, 180)
BLUE = (50, 120, 255)
GREEN = (50, 200, 80)
RED = (220, 50, 50)
YELLOW = (255, 210, 0)


def visualize(env, agent, agent_name):
    pygame.init()

    width = env.GRIDY * CELL_SIZE
    height = env.GRIDX * CELL_SIZE + PANEL_HEIGHT

    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Energy Maze - " + agent_name)

    clock = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 22)

    s = env.reset()
    total_reward = 0
    done = False
    running = True
    paused = False

    while running:

        # Obsluga zdarzen
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

                if event.key == pygame.K_SPACE:
                    paused = not paused

                if event.key == pygame.K_r:
                    s = env.reset()
                    total_reward = 0
                    done = False
                    paused = False

        if not running:
            break

        # Rysowanie tla
        screen.fill(WHITE)

        # Rysowanie labiryntu
        for i in range(env.GRIDX):
            for j in range(env.GRIDY):

                cell = env.rt[i][j]
                color = WHITE

                if cell == WALL:
                    color = BLACK

                elif cell == GOAL:
                    color = GREEN

                elif cell == TRAP:
                    color = RED

                elif cell == BATTERY:
                    index = env.batteries.index((i, j))

                    if not (env.b & (1 << index)):
                        color = YELLOW

                rect = pygame.Rect(
                    j * CELL_SIZE,
                    i * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE
                )

                pygame.draw.rect(screen, color, rect)
                pygame.draw.rect(screen, GRAY, rect, 1)

        # Rysowanie agenta
        pygame.draw.circle(
            screen,
            BLUE,
            (
                env.y * CELL_SIZE + CELL_SIZE // 2,
                env.x * CELL_SIZE + CELL_SIZE // 2
            ),
            CELL_SIZE // 3
        )

        # Panel informacji
        panel_y = env.GRIDX * CELL_SIZE

        texts = [
            f"Agent: {agent_name}",
            f"Energia: {env.energy}/{env.MAX_ENERGY}",
            f"Kroki: {env.steps}/{env.MAX_STEPS}",
            f"Suma nagrod: {total_reward}"
        ]

        if done:
            if env.success:
                texts.append("SUKCES - osiagnieto mete")
            elif env.energy == 0:
                texts.append("PORAZKA - brak energii")
            else:
                texts.append("PORAZKA - limit krokow")

        elif paused:
            texts.append("PAUZA")

        else:
            texts.append("Epizod w trakcie")

        for i, text in enumerate(texts):
            label = font.render(text, True, BLACK)
            screen.blit(label, (10, panel_y + 5 + i * 27))

        pygame.display.flip()
        clock.tick(FPS)

        # Wykonanie akcji przez agenta
        if not done and not paused:
            a = agent.choose_action(s, training=False)
            s, r, done = env.step(a)
            total_reward += r

    pygame.quit()