import psycopg2
from psycopg2.extras import execute_values
import pandas as pd
import os

# إعدادات الاتصال (قم بتعديل كلمة المرور حسب إعداداتك)
# Database connection settings
DB_CONFIG = {
    "dbname": "weather_db",
    "user": "postgres",
    "password": "115599", # <--- غير كلمة المرور هنا
    "host": "localhost",
    "port": "5432"
}

def load_data_to_postgres(df):
    """
    Inserts a Pandas DataFrame into the PostgreSQL table.
    إدخال بيانات DataFrame إلى جدول PostgreSQL.
    """
    if df.empty:
        print("No data to load into database.")
        return

    conn = None
    try:
        # الاتصال بالقاعدة
        # Connecting to the database
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()

        # تحويل الـ DataFrame إلى قائمة من القيم (Rows)
        # Converting DataFrame to a list of tuples
        records = df.to_records(index=False).tolist()

        # استعلام الإدخال
        # SQL query for insertion
        query = """
            INSERT INTO sensor_data (timestamp, device, city, temperature, humidity)
            VALUES %s
        """

        # استخدام execute_values للإدخال الجماعي لسرعة الأداء
        # Bulk insert for better performance
        execute_values(cursor, query, records)

        conn.commit()
        print(f"Successfully loaded {len(records)} records to PostgreSQL.")

    except Exception as e:
        print(f"Database error: {e}")
        if conn:
            conn.rollback()
    finally:
        if conn:
            cursor.close()
            conn.close()

if __name__ == "__main__":
    # تجربة تحميل البيانات المنظفة
    # Testing loading the cleaned data
    CLEANED_FILE = "data/cleaned/cleaned_sensors.csv"
    if os.path.exists(CLEANED_FILE):
        df = pd.read_csv(CLEANED_FILE)
        load_data_to_postgres(df)
    else:
        print("Cleaned data not found. Run cleaner.py first.")