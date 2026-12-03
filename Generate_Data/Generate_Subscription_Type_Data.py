subscription_types = [
    ('Поминутный', 0, 0, 7.99),
    ('День', 299, 0, 2.99),
    ('Неделя', 990, 0, 1.99),
    ('Месяц', 2490, 0, 0.99),
    ('Год', 19990, 0, 0.49),
    ('Покилометровый', 0, 15.00, 0),
]

duration_days = {
    'Поминутный': 1,
    'День': 1,
    'Неделя': 7,
    'Месяц': 30,
    'Год': 365,
    'Покилометровый': 1,
}

def generate_subscription_type_data(cursor):
    print("Начало генерации Subscription_Type")
    cursor.executemany('INSERT INTO "Subscription_Type" ("Name", "Price", "Price_Per_Km", "Price_Per_Minute") VALUES (%s, %s, %s, %s)', subscription_types)
    print("Генерация Subscription_Type успешна")
