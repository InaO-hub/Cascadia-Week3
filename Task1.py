import random

up = False
attempts = 0

while not up:
    attempts += 1
    up = random.random() < 0.45

print("Attempts:", attempts)