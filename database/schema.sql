-- Creating the sensor_data table
-- إنشاء جدول بيانات الحساسات
CREATE TABLE IF NOT EXISTS sensor_data (
    id SERIAL PRIMARY KEY,              -- معرف تلقائي
    timestamp TIMESTAMP NOT NULL,        -- وقت القراءة
    device VARCHAR(50) NOT NULL,        -- اسم الجهاز
    city VARCHAR(50),                   -- المدينة
    temperature FLOAT,                  -- درجة الحرارة
    humidity INT                        -- الرطوبة
);

-- Note: Ensure you create the database named 'weather_db' manually first.
-- ملاحظة: تأكد من إنشاء قاعدة بيانات باسم weather_db يدوياً أولاً.