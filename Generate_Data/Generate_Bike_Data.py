import random

from faker import Faker

from Generate_Data.Cities import random_coords, to_point

def generate_bike_data(cursor, count):
    print("Начало генерации", count, "Bike")
    fake = Faker('ru_RU')

    cursor.execute('SELECT "Bike_Model_id", "Maximum_Battery_Charge" FROM "Bike_Model"')
    bike_models = cursor.fetchall()

    cursor.execute('SELECT "Forbidden_Zone_id", center(box("Points_List")) FROM "Forbidden_Zone"')
    zones = cursor.fetchall()

    bikes = []
    for i in range(count):
        bike_model_id, maximum_battery_charge = random.choice(bike_models)
        current_charge = random.randint(0, maximum_battery_charge)
        forbidden_zone_id = None
        if zones and random.random() < 0.05:
            forbidden_zone_id, location = random.choice(zones)
        else:
            location = to_point(*random_coords(0.2))
        created_at = fake.date_time_between(start_date='-1000d', end_date='-30d')
        bikes.append((location, current_charge, bike_model_id, forbidden_zone_id, created_at))
    cursor.executemany('INSERT INTO "Bike" ("Location", "Current_Charge", "Bike_Model_id", "Forbidden_Zone_id", "Created_at") VALUES (%s, %s, %s, %s, %s)', bikes)
    print("Генерация Bike успешна")
