import random

def caminar(pasos):
    x = 0
    y = 0
    direcciones = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    for _ in range(pasos):
        dx, dy = random.choice(direcciones)
        x += dx
        y += dy
        print("Paso", _ + 1, "Dirección:", dx, dy, "Posición:", x, y)

    return x, y

print(caminar(5))


