import os

import psycopg2
from Generate_Data.Generate_User_Data import *
from Generate_Data.Generate_Bike_Model_Data import *
from Generate_Data.Generate_Forbidden_Zone_Data import *
from Generate_Data.Generate_Bike_Data import *
from Generate_Data.Generate_Subscription_Type_Data import *
from Generate_Data.Generate_Subscription_Data import *
from Generate_Data.Generate_Ride_Data import *

DB_CONFIG = {
    'dbname': 'VeLeK',
    'user': 'root',
    'password': 'root',
    'host': 'localhost',
    'port': '5432'
}

SCHEMA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'schema.sql')

def create_connection():
    try:
        connection_ = psycopg2.connect(**DB_CONFIG)
        connection_.autocommit = False
        print("Подключение к БД Успешно")
        return connection_
    except Exception as e:
        print("Ошибка подключения:", e)

def create_schema(cursor):
    print("Создание таблиц из schema.sql")
    with open(SCHEMA_FILE, encoding='utf-8') as file:
        cursor.execute(file.read())
    print("Таблицы созданы")

if __name__ == "__main__":
    connection = create_connection()
    if not connection:
        exit(0)
    cursor = connection.cursor()
    try:
        create_schema(cursor)
        print("Начало Генерации:")
        generate_subscription_type_data(cursor)
        generate_bike_model_data(cursor)
        generate_user_data(cursor, 10000)
        generate_forbidden_zone_data(cursor, 200)
        generate_bike_data(cursor, 10000)
        generate_subscription_data(cursor, 10000)
        generate_ride_data(cursor, 10000)
        connection.commit()
        print("Генерация завершена")
    except Exception as e:
        print("Ошибка заполнения:", e)
        connection.rollback()
    if cursor:
        cursor.close()
    if connection:
        connection.close()
    print("Подключение к БД закрыто")
