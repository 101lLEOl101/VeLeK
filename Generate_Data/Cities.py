import random

cities = (
    ('Москва', 37.617300, 55.755826),
    ('Санкт-Петербург', 30.335099, 59.934280),
    ('Новосибирск', 82.935732, 55.008355),
    ('Екатеринбург', 60.605702, 56.838926),
    ('Казань', 49.108795, 55.796289),
    ('Нижний Новгород', 44.005986, 56.326887),
    ('Красноярск', 92.893248, 56.015283),
    ('Челябинск', 61.436843, 55.164442),
    ('Самара', 50.101801, 53.195533),
    ('Омск', 73.368212, 54.989342),
)

def random_coords(spread):
    city, x, y = random.choice(cities)
    return round(x + random.uniform(-spread, spread), 6), round(y + random.uniform(-spread, spread), 6)

def shift_coords(x, y, spread):
    return round(x + random.uniform(-spread, spread), 6), round(y + random.uniform(-spread, spread), 6)

def to_point(x, y):
    return f"({x}, {y})"
