import random
from datetime import datetime, timedelta

from Generate_Data.Cities import random_coords, shift_coords, to_point

def generate_ride_data(cursor, count):
    print("Начало генерации", count, "Ride")
    now = datetime.now()

    cursor.execute('''
        SELECT s."Subscription_id", s."User_id", s."Start_Time", s."End_Time", s."Status"
        FROM "Subscription" s
        JOIN "Payment" p ON p."Payment_id" = s."Payment_id"
        WHERE p."Status" = 'SUCCEEDED' ''')
    subscriptions = cursor.fetchall()

    cursor.execute('SELECT "Bike_id" FROM "Bike" WHERE "Forbidden_Zone_id" IS NULL')
    bike_ids = [bike[0] for bike in cursor.fetchall()]

    busy_bikes = set()
    busy_users = set()
    rides = []
    for i in range(count):
        subscription_id, user_id, sub_start, sub_end, sub_status = random.choice(subscriptions)
        bike_id = random.choice(bike_ids)

        start_x, start_y = random_coords(0.15)
        start_point = to_point(start_x, start_y)

        is_active = (sub_status == 'ACTIVE' and random.random() < 0.1
                     and bike_id not in busy_bikes and user_id not in busy_users)
        if is_active:
            busy_bikes.add(bike_id)
            busy_users.add(user_id)
            start_time = now - timedelta(minutes=random.randint(1, 60))
            rides.append((start_time, None, start_point, None, 'ACTIVE', user_id, bike_id, subscription_id))
            continue

        latest_start = min(sub_end, now) - timedelta(minutes=5)
        if latest_start <= sub_start:
            latest_start = sub_start + timedelta(minutes=1)
        start_time = sub_start + (latest_start - sub_start) * random.random()
        end_time = start_time + timedelta(minutes=random.randint(3, 120), seconds=random.randint(0, 59))
        end_point = to_point(*shift_coords(start_x, start_y, 0.03))
        rides.append((start_time, end_time, start_point, end_point, 'INACTIVE', user_id, bike_id, subscription_id))

    cursor.executemany('INSERT INTO "Ride" ("Start_Time", "End_Time", "Start_Point", "End_Point", "Status", "User_id", "Bike_id", "Subscription_id") VALUES (%s, %s, %s, %s, %s, %s, %s, %s)', rides)
    print("Генерация Ride успешна")
