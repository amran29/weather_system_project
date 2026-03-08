import os
import json
import random
import time
import schedule
from faker import Faker
from datetime import datetime
import sys

# إضافة المجلد الرئيسي للمشروع إلى المسار لكي نتمكن من استيراد الموديل
# Adding the project root to sys.path to allow importing from 'models'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from models.sensor_model import SensorRecord

# تهيئة مكتبة Faker لتوليد بيانات عشوائية
# Initializing Faker
fake = Faker()

# تحديد المسار الذي سيتم حفظ الملفات فيه
# Defining the path where JSON files will be saved
DATA_PATH = "data/incoming"

# التأكد من أن المجلد موجود، وإذا لم يكن موجوداً سيتم إنشاؤه
# Ensuring the directory exists
if not os.path.exists(DATA_PATH):
    os.makedirs(DATA_PATH)

def generate_sensor_reading():
    """
    Function to generate a random sensor reading and save it as a JSON file.
    دالة لتوليد قراءة عشوائية وحفظها في ملف JSON.
    """
    try:
        # توليد قيم عشوائية
        # Generating random values
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        device_id = f"device_{random.randint(1, 5)}" # محاكاة 5 أجهزة
        city_name = random.choice(["Sanaa", "Aden", "Taiz", "Ibb", "Hadramout"])
        temp = round(random.uniform(15.0, 40.0), 2)  # حرارة بين 15 و 40
        hum = random.randint(30, 90)                 # رطوبة بين 30% و 90%

        # إنشاء كائن من الموديل الذي صممناه سابقاً (تطبيق OOP)
        # Creating an object from the SensorRecord class
        record = SensorRecord(current_time, device_id, city_name, temp, hum)

        # تحويل الكائن إلى قاموس وحفظه كملف JSON
        # Converting the object to a dictionary and saving it as JSON
        file_name = f"{DATA_PATH}/reading_{int(time.time())}.json"
        
        with open(file_name, 'w') as json_file:
            json.dump(record.to_dict(), json_file, indent=4)

        print(f"Success: Data generated and saved to {file_name}")

    except Exception as e:
        print(f"Error occurred: {e}")

# استخدام مكتبة schedule لتشغيل الدالة كل ثانية واحدة
# Scheduling the task to run every 1 second
schedule.every(1).seconds.do(generate_sensor_reading)

if __name__ == "__main__":
    print("Starting the Weather Data Generator (Press Ctrl+C to stop)...")
    
    # حلقة تكرار لا نهائية لتشغيل المجدول
    # Infinite loop to keep the scheduler running
    while True:
        schedule.run_pending()
        time.sleep(1)