import random

position = 0

for step in range(10):
    move = random.choice([-1, 1])
    position += move
    print("Step", step, "Position:", position)