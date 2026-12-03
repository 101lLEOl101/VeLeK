import random
from datetime import datetime, timedelta

from faker import Faker

from Generate_Data.Generate_Subscription_Type_Data import duration_days

payment_systems = ('МИР', 'Visa', 'Mastercard', 'СБП', 'ЮMoney', 'SberPay', 'T-Pay')

def generate_subscription_data(cursor, count):
    print("Начало генерации", count, "Payment и Subscription")
    fake = Faker('ru_RU')
    now = datetime.now()

    cursor.execute('SELECT "User_id", "Created_at" FROM "User"')
    users = cursor.fetchall()

    cursor.execute('SELECT "Subscription_Type_id", "Name", "Price" FROM "Subscription_Type"')
    subscription_types = cursor.fetchall()

    for i in range(count):
        user_id, user_created_at = random.choice(users)
        subscription_type_id, type_name, price = random.choice(subscription_types)

        start_time = fake.date_time_between(start_date=user_created_at, end_date='now')
        end_time = start_time + timedelta(days=duration_days[type_name])

        roll = random.random()
        if roll < 0.88:
            payment_status = 'SUCCEEDED'
        elif roll < 0.97:
            payment_status = 'FAILED'
        else:
            payment_status = 'PROCESSING'
        payment_system = random.choice(payment_systems)
        payment_identifier = fake.uuid4()
        cursor.execute(
            'INSERT INTO "Payment" ("Amount", "Status", "Payment_System", "Payment_Identifier", "Created_at") VALUES (%s, %s, %s, %s, %s) RETURNING "Payment_id"',
            (price, payment_status, payment_system, payment_identifier, start_time))
        payment_id = cursor.fetchone()[0]

        if payment_status == 'SUCCEEDED' and end_time > now:
            status = 'ACTIVE'
        else:
            status = 'INACTIVE'
        cursor.execute(
            'INSERT INTO "Subscription" ("Status", "Start_Time", "End_Time", "Subscription_Type_id", "Payment_id", "User_id") VALUES (%s, %s, %s, %s, %s, %s)',
            (status, start_time, end_time, subscription_type_id, payment_id, user_id))
    print("Генерация Payment и Subscription успешна")
