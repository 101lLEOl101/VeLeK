import random

from Generate_Data.Cities import random_coords

def generate_forbidden_zone_data(cursor, count):
    print("Начало генерации", count, "Forbidden_Zone")
    zones = []
    for i in range(count):
        x, y = random_coords(0.1)
        size = round(random.uniform(0.002, 0.01), 6)
        x2, y2 = round(x + size, 6), round(y + size, 6)
        square = f"(({x}, {y}), ({x2}, {y}), ({x2}, {y2}), ({x}, {y2}))"
        zones.append((square,))
    cursor.executemany('INSERT INTO "Forbidden_Zone" ("Points_List") VALUES (%s)', zones)
    print("Генерация Forbidden_Zone успешна")
