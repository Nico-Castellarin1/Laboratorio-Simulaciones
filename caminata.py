import random

def caminar(pasos):
    x, y = 0, 0
    direcciones = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    for _ in range(pasos):
        dx, dy = random.choice(direcciones)
        x += dx
        y += dy

    return x, y

print(caminar(0))
print(caminar(1))
print(caminar(100))
