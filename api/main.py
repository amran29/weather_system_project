from fastapi import FastAPI, HTTPException
import psycopg2
from psycopg2.extras import RealDictCursor
import uvicorn

# تهيئة تطبيق FastAPI
# Initializing FastAPI app
app = FastAPI(title="Smart Weather API")

# إعدادات الاتصال (يجب أن تكون مطابقة لملف db.py)
# Database configuration
DB_CONFIG = {
    "dbname": "weather_db",
    "user": "postgres",
    "password": "115599", # <--- ضع كلمة المرور الخاصة بك هنا
    "host": "localhost",
    "port": "5432"
}

def get_db_connection():
    """
    Helper function to create a database connection.
    دالة مساعدة لإنشاء اتصال بقاعدة البيانات.
    """
    return psycopg2.connect(**DB_CONFIG)

@app.get("/")
def home():
    """Welcome message."""
    return {"message": "Welcome to the Smart Weather Monitoring API"}

@app.get("/raw")
def get_all_readings():
    """
    Fetch all sensor readings from the database.
    جلب جميع القراءات من قاعدة البيانات.
    """
    try:
        conn = get_db_connection()
        # استخدام RealDictCursor يجعل النتائج تعود كقاموس (JSON) بدلاً من Tuple
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        cursor.execute("SELECT * FROM sensor_data ORDER BY timestamp DESC")
        records = cursor.fetchall()
        
        cursor.close()
        conn.close()
        return records
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/device/{device_id}")
def get_device_readings(device_id: str):
    """
    Fetch readings for a specific device.
    جلب قراءات جهاز معين فقط.
    """
    try:
        conn = get_db_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        query = "SELECT * FROM sensor_data WHERE device = %s ORDER BY timestamp DESC"
        cursor.execute(query, (device_id,))
        records = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        if not records:
            raise HTTPException(status_code=404, detail=f"Device {device_id} not found")
            
        return records
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    # تشغيل السيرفر المحلي على منفذ 8000
    # Running the server on port 8000
    print("Starting API Server...")
    uvicorn.run(app, host="127.0.0.1", port=8000)