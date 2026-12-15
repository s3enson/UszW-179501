from environment import Environment
from q_learning import QLearning
from visualization import visualize

env = Environment()

agent = QLearning(env, epsilon=0.1, gamma=0.95, alpha=0.1)
# agent = RandomAgent(env)

# Trening agenta
print("Rozpoczecie treningu")

rewards, steps, successes = agent.train(episodes=10000)

print("Zakonczono trening")
print("Skutecznosc ostatnich 1000 epizodow:",
      sum(successes[-1000:]) / 1000 * 100, "%")

# Wizualizacja wytrenowanego agenta
visualize(env, agent, "Q-Learning")
# visualize(env, agent, "Random Agent")

print("Skutecznosc calego treningu:",
      sum(successes) / len(successes) * 100, "%")