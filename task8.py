import random

devices = ["pos-01", "pos-02", "cam-02"]
for device in devices:
    for attempt in range (3):
        ok = random.random() < 0.45
        if ok:
            break
results = {}
for device in devices:
    ok = random.random() < 0.45
    if ok:
        break
results[device] = "up"  if ok else "down"