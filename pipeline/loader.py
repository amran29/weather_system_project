import pandas as pd
import os
import sys

# إضافة المجلد الرئيسي للمشروع لكي نتمكن من الوصول للمجلدات الأخرى
# Adding the project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from database.db import load_data_to_postgres

# مسار البيانات المنظفة
CLEANED_DATA_FILE = "data/cleaned/cleaned_sensors.csv"

def run_loader():
    """
    Reads the cleaned CSV and loads it into the database.
    قراءة ملف CSV المنظف ورفعه إلى قاعدة البيانات.
    """
    print(f"Checking for cleaned data at: {CLEANED_DATA_FILE}")

    # التأكد من وجود الملف المنظف
    if os.path.exists(CLEANED_DATA_FILE):
        # قراءة البيانات
        df = pd.read_csv(CLEANED_DATA_FILE)
        
        print("Starting the loading process to PostgreSQL...")
        
        # استدعاء دالة الرفع من ملف قاعدة البيانات
        load_data_to_postgres(df)
        
        print("Data Pipeline: Loader finished successfully.")
    else:
        print("Error: No cleaned data found. Please run cleaner.py first.")

if __name__ == "__main__":
    run_loader()