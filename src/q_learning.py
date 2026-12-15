import random
from numpy import zeros

ACTIONS = [0, 1, 2, 3]


class QLearning:
    def __init__(self, env, epsilon=0.1, gamma=0.95, alpha=0.1):
        self.env = env
        self.epsilon = epsilon
        self.gamma = gamma
        self.alpha = alpha

        self.Q = zeros((
            env.GRIDX,
            env.GRIDY,
            env.MAX_ENERGY + 1,
            2 ** env.BATTERIES_NUMBER,
            len(ACTIONS)
        ), float)

    def choose_action(self, s, training=True):
        max_Q = max(self.Q[s])

        greedy_actions = [
            a for a in ACTIONS if self.Q[s][a] == max_Q
        ]

        if training and random.random() < self.epsilon:
            return random.choice(ACTIONS)

        return random.choice(greedy_actions)

    def train(self, episodes=10000):
        rewards = []
        steps_history = []
        successes = []

        for episode in range(episodes):
            s = self.env.reset()
            steps = 0
            total_reward = 0
            done = False

            while not done:
                # Wybor akcji epsilon-greedy
                a = self.choose_action(s)

                # Wykonanie kroku srodowiska
                s_prime, r, done = self.env.step(a)

                # Aktualizacja Q-learning
                if not done:
                    delta = r + self.gamma * max(self.Q[s_prime]) \
                            - self.Q[s][a]
                else:
                    delta = r - self.Q[s][a]

                self.Q[s][a] += self.alpha * delta

                s = s_prime
                steps += 1
                total_reward += r

            rewards.append(total_reward)
            steps_history.append(steps)
            successes.append(int(self.env.success))

        return rewards, steps_history, successes