from faker import Faker

def generate_user_data(cursor, count):
    print("Начало генерации", count, "User")
    fake = Faker('ru_RU')
    users = []
    for i in range(count):
        login = f"{fake.user_name()}_{i}"
        password_hash = fake.sha256()
        created_at = fake.date_time_between(start_date='-1000d', end_date='-30d')
        users.append((login, password_hash, created_at))
    cursor.executemany('INSERT INTO "User" ("Login", "Password_Hash", "Created_at") VALUES (%s, %s, %s)', users)
    print("Генерация User успешна")
