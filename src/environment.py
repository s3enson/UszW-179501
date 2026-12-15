from maze import GRID77, WALL, TRAP, BATTERY


class Environment:
    def __init__(self):
        self.GRIDX, self.GRIDY, self.START, \
            self.TERMINAL, self.rt = GRID77()

        # Parametry energii
        self.MAX_ENERGY = 20
        self.START_ENERGY = 20
        self.MOVE_COST = 1
        self.TRAP_COST = 5
        self.BATTERY_ENERGY = 5
        self.MAX_STEPS = 100

        # Nagrody
        self.REWARD_MOVE = -1
        self.REWARD_WALL = -2
        self.REWARD_BATTERY = 5
        self.REWARD_TRAP = -20
        self.REWARD_GOAL = 100
        self.REWARD_NO_ENERGY = -100

        # Dostepne ruchy
        self.MOVES = [
            (-1, 0),  # 0 - gora
            (1, 0),   # 1 - dol
            (0, -1),  # 2 - lewo
            (0, 1)    # 3 - prawo
        ]

        # Wyszukiwanie baterii na planszy
        self.batteries = []

        for i in range(self.GRIDX):
            for j in range(self.GRIDY):
                if self.rt[i][j] == BATTERY:
                    self.batteries.append((i, j))

        self.BATTERIES_NUMBER = len(self.batteries)

        self.reset()

    def reset(self):
        self.x, self.y = self.START
        self.energy = self.START_ENERGY
        self.b = 0
        self.steps = 0
        self.done = False
        self.success = False

        return self.get_state()

    def get_state(self):
        return self.x, self.y, self.energy, self.b

    def step(self, action):
        if self.done:
            raise RuntimeError("Epizod zostal zakonczony")

        # Koszt wykonania akcji
        self.steps += 1
        self.energy -= self.MOVE_COST
        reward = self.REWARD_MOVE

        # Wyznaczenie nowej pozycji
        dx, dy = self.MOVES[action]
        nx = self.x + dx
        ny = self.y + dy

        # Sprawdzenie scian i granic planszy
        if not (0 <= nx < self.GRIDX and
                0 <= ny < self.GRIDY) or \
                self.rt[nx][ny] == WALL:

            reward = self.REWARD_WALL

        else:
            self.x, self.y = nx, ny
            cell = self.rt[self.x][self.y]

            # Wejscie w pulapke
            if cell == TRAP:
                self.energy -= self.TRAP_COST
                reward += self.REWARD_TRAP

            # Zebranie baterii
            elif cell == BATTERY:
                index = self.batteries.index(
                    (self.x, self.y)
                )

                if not (self.b & (1 << index)):
                    self.b |= (1 << index)

                    self.energy = min(
                        self.MAX_ENERGY,
                        self.energy + self.BATTERY_ENERGY
                    )

                    reward = self.REWARD_BATTERY

        self.energy = max(0, self.energy)

        # Warunki zakonczenia epizodu
        if self.energy == 0:
            reward = self.REWARD_NO_ENERGY
            self.done = True

        elif (self.x, self.y) == self.TERMINAL:
            reward = self.REWARD_GOAL
            self.done = True
            self.success = True

        elif self.steps >= self.MAX_STEPS:
            self.done = True

        return self.get_state(), reward, self.done