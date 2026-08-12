import random

devices = ["Gateway", "DB-Server", "Web-Server", "Backup-NAS"]

for device in devices:
    status = "down"
    for check in range(4):
        if random.random() < 0.45:
            status = "ok"
            break  
    print(f"{device}: {status}")