from faker import Faker
import psycopg2
from datetime import date

fake = Faker()

conn = psycopg2.connect(
    host="localhost",
    port=5000,
    dbname="DB",
    user="DB_user",
    password="DB_password"
)

cur = conn.cursor()

# Пример: загрузка клиентов
for _ in range(20):
    cur.execute("""
        INSERT INTO clients (first_name, last_name, phone, email, registration_date)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        fake.first_name(),
        fake.last_name(),
        fake.phone_number(),
        fake.email(),
        date.today()
    ))

conn.commit()
cur.close()
conn.close()

print("Dummy data loaded into Postgres")
