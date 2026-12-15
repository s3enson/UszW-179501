import random

ACTIONS = [0, 1, 2, 3]


class RandomAgent:
    def __init__(self, env):
        self.env = env

    def choose_action(self, s=None, training=False):
        return random.choice(ACTIONS)

    def run(self, episodes=1000):
        rewards = []
        steps_history = []
        successes = []

        for episode in range(episodes):
            s = self.env.reset()
            steps = 0
            total_reward = 0
            done = False

            while not done:
                # Losowy wybor akcji
                a = self.choose_action(s)

                # Wykonanie kroku srodowiska
                s, r, done = self.env.step(a)

                steps += 1
                total_reward += r

            rewards.append(total_reward)
            steps_history.append(steps)
            successes.append(int(self.env.success))

        return rewards, steps_history, successes