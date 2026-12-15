from environment import Environment

env = Environment()

s = env.reset()
print("Stan poczatkowy:", s)

actions = [3, 3, 1, 1, 3, 3]

for a in actions:
    s, r, done = env.step(a)

    print(f"Akcja: {a} | Stan: {s} | "
          f"Nagroda: {r} | Koniec: {done}")

    if done:
        break