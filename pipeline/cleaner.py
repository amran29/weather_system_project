import pandas as pd
import os

# مسار حفظ البيانات المنظفة
# Path to save the cleaned data
CLEANED_DATA_PATH = "data/cleaned/cleaned_sensors.csv"

def clean_data(df):
    """
    Cleans the sensor data by removing duplicates, handling missing values, and correcting types.
    تنظيف بيانات الحساسات عبر إزالة التكرار، معالجة القيم المفقودة، وتصحيح أنواع البيانات.
    """
    if df.empty:
        print("Cleaning skipped: DataFrame is empty.")
        return df

    # 1. إزالة الصفوف المكررة تماماً
    # Removing exact duplicate rows
    initial_count = len(df)
    df = df.drop_duplicates()
    
    # 2. معالجة القيم المفقودة (حذف أي صف يحتوي على قيمة فارغة)
    # Handling missing values (dropping any row with NaNs)
    df = df.dropna()

    # 3. تصحيح أنواع البيانات (تأمين أن الحرارة رقم عشري والرطوبة رقم صحيح)
    # Ensuring correct data types
    df['temperature'] = df['temperature'].astype(float)
    df['humidity'] = df['humidity'].astype(int)

    # 4. تحويل العمود الزمني إلى نوع Datetime (مهم جداً للتحليل اللاحق)
    # Converting timestamp to actual datetime objects
    df['timestamp'] = pd.to_datetime(df['timestamp'])

    # 5. فلترة البيانات غير المنطقية (اختياري - مثلاً حرارة تحت الصفر المطلق أو فوق الـ 60)
    # Filtering out unrealistic data (e.g., temp > 60)
    df = df[(df['temperature'] >= -50) & (df['temperature'] <= 60)]

    final_count = len(df)
    print(f"Cleaning finished: Removed {initial_count - final_count} rows. {final_count} rows remaining.")

    # حفظ النسخة النظيفة في ملف CSV للرجوع إليها لاحقاً
    # Saving the cleaned data to a CSV file
    os.makedirs(os.path.dirname(CLEANED_DATA_PATH), exist_ok=True)
    df.to_csv(CLEANED_DATA_PATH, index=False)
    print(f"Cleaned data saved to {CLEANED_DATA_PATH}")

    return df

if __name__ == "__main__":
    # استيراد دالة القراءة من الملف السابق لتجربة التنظيف
    # Importing the reader function to test the cleaner
    from reader import read_all_json_files
    
    raw_df = read_all_json_files()
    cleaned_df = clean_data(raw_df)
    
    if not cleaned_df.empty:
        print("\n--- Cleaned Data Types ---")
        print(cleaned_df.dtypes)