import random

N = 1000
count = 0

for i in range(N):
    if random.randint(1, 6) == 6:
        count += 1

print("Probability of getting 6:", count / N)