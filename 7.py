import numpy as np

N = 1000
eyes = np.random.randint(1, 7, N)

six = np.sum(eyes == 6)

print("Got six:", six)
print("Probability:", six / N)