import numpy as np

N = 10000

black = np.random.randint(1, 7, N)
green = np.random.randint(1, 7, N)

success = np.sum(black > green)

print("Probability:", success / N)