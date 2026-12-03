bike_models = [
    ('Giant Explore E+', 25, 100),
    ('Scott Sub Cross eRIDE', 25, 100),
    ('Stels Electro 24', 30, 100),
    ('Format E-1412', 25, 100),
    ('Atom City E', 20, 100),
    ('Welt Urban E', 25, 100),
    ('Polygon Path E', 30, 100),
    ('Stark E-Cruiser', 35, 100),
    ('Aspect E-Street', 28, 100),
    ('Stinger E-Flex', 32, 100),
]

def generate_bike_model_data(cursor):
    print("Начало генерации Bike_Model")
    cursor.executemany('INSERT INTO "Bike_Model" ("Name", "Maximum_Speed", "Maximum_Battery_Charge") VALUES (%s, %s, %s)', bike_models)
    print("Генерация Bike_Model успешна")
