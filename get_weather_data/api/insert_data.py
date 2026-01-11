from my_script import fetch_data
import psycopg2

def connect_to_db():
    print('Connecting to the Postgress DB...')
    try:
        conn = psycopg2.connect(
            host="db",
            port=5432,
            dbname='DB',
            user='DB_user',
            password='DB_password'
        )
        return conn
    except psycopg2.Error as e:
        print(f'Database connection failed: {e}')
        raise


def create_table(conn):
    print('Creating table if...')
    try:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE SCHEMA IF NOT EXISTS dev;
            CREATE TABLE IF NOT EXISTS dev.raw_weather_data (
                id SERIAL PRIMARY KEY,
                city TEXT,
                temperature FLOAT,
                weather_descriptions TEXT,
                wind_speed FLOAT,
                time TIMESTAMP,
                inserted_at TIMESTAMP,
                utc_offset FLOAT
            );
            

        """)
        conn.commit()
        print("Table was created")
        

    except psycopg2.Error as e:
        print(f'Failed to create table: {e}')
        raise

def insert_records(conn, data):
    print('Inserting weather data into the db')
    try:
        weather = data['current']
        location = data['location']
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO dev.raw_weather_data(
            
                city,
                temperature,
                weather_descriptions,
                wind_speed,
                time,
                inserted_at,
                utc_offset
            )VALUES (%s, %s, %s, %s, %s, NOW(), %s)
            """,(
                location['name'],
                weather['temperature'],
                weather['weather_descriptions'][0],
                weather['wind_speed'],
                location['localtime'],
                location['utc_offset']

            )
                 
            )
        conn.commit()
        print('Data successfully inserted')
    except psycopg2.Error as e:
        print(f'Error inserting data: {e}')                
                  


# def main():
#     try:

#         data = mock_fetch_data()
#         conn = connect_to_db()
#         create_table(conn)
#         insert_records(conn, data)
#     except Exception as e:
#         print(f'Error occured somehow: {e}')  
#     finally:
#         if conn in locals():
#             conn.close()
#             print('DB connection closed')
# main()                  

def main():
    data = fetch_data()
    with connect_to_db() as conn:
        create_table(conn)
        insert_records(conn, data)
