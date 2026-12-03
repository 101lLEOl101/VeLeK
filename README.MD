# VeLeK: база данных велопроката

Схема в `schema.sql` (физическая модель VeLeK_Phisical), заполнение тестовыми данными в `main.py` и `Generate_Data/`.

## Быстрый старт через Docker
```bash
docker compose up -d
```
Поднимется контейнер `VeLeK` (PostgreSQL 16) с уже созданными и заполненными таблицами (дамп `docker/init.sql`).
Подключение: `localhost:5432`, БД `VeLeK`, пользователь `root`, пароль `root`.
Дамп применяется только при первом запуске. Чтобы пересоздать базу с нуля: `docker compose down -v && docker compose up -d`.

## Руководство по запуску (генерация данных заново)
### 1. Запустите PostgreSQL на localhost с такими параметрами
```bash
POSTGRES_DB: VeLeK
POSTGRES_USER: root
POSTGRES_PASSWORD: root
ports: 5432:5432
```
Например, через Docker:
```bash
docker run -d --name velek -e POSTGRES_DB=VeLeK -e POSTGRES_USER=root -e POSTGRES_PASSWORD=root -p 5432:5432 postgres:16
```
### 2. Установите Python 3 и создайте виртуальное окружение
#### Linux & Mac
```bash
python3 -m venv .venv
source .venv/bin/activate
```
#### Windows
```bash
python -m venv .venv
.venv\Scripts\activate
```
### 3. Установите зависимости
```bash
pip install --upgrade pip
pip install -r requirements.txt
```
### 4. Запуск
```bash
python3 main.py
```
`main.py` сам выполняет `schema.sql` (удаляет и заново создаёт таблицы), а затем заполняет их. Всё идёт в одной транзакции: при ошибке ничего не сохранится.
Только схему без данных можно создать так: `psql -h localhost -U root -d VeLeK -f schema.sql`.

## Что генерируется
| Таблица | Строк |
|---|---|
| Subscription_Type | 6 |
| Bike_Model | 10 |
| User | 10 000 |
| Forbidden_Zone | 200 |
| Bike | 10 000 |
| Payment + Subscription | 10 000 + 10 000 |
| Ride | 10 000 |

Координаты хранятся как `point(долгота, широта)`.
