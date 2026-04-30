import random

x, y = 0, 0

for step in range(10):
    direction = random.choice(['N','S','E','W'])

    if direction == 'N':
        y += 1
    elif direction == 'S':
        y -= 1
    elif direction == 'E':
        x += 1
    else:
        x -= 1

    print(f"Step {step}: ({x}, {y})")