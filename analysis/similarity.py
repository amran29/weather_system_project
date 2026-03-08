import numpy as np
import pandas as pd
import os

# مسار ملف البيانات المنظفة
# Path to the cleaned CSV file
DATA_FILE = "data/cleaned/cleaned_sensors.csv"

def analyze_weather_stats(df):
    """
    Using Numpy to calculate basic statistics.
    استخدام Numpy لحساب الإحصائيات الأساسية.
    """
    if df.empty:
        return
    
    # تحويل عمود الحرارة إلى Numpy Array لسرعة المعالجة
    # Converting temperature column to a Numpy array
    temps = df['temperature'].values
    
    print("\n--- Basic Numpy Analysis ---")
    print(f"Average Temperature: {np.mean(temps):.2f}°C") # المتوسط الحسابي
    print(f"Max Temperature: {np.max(temps):.2f}°C")     # أعلى درجة
    print(f"Min Temperature: {np.min(temps):.2f}°C")     # أقل درجة
    print(f"Standard Deviation: {np.std(temps):.2f}")    # الانحراف المعياري

def calculate_cosine_similarity(df, device_a, device_b):
    """
    Calculate similarity between two devices based on their last 5 readings.
    حساب التشابه بين جهازين بناءً على آخر 5 قراءات لكل منهما.
    """
    # تصفية البيانات لكل جهاز وأخذ آخر 5 قراءات حرارة
    # Filtering data for each device and taking the last 5 readings
    data_a = df[df['device'] == device_a]['temperature'].tail(5).values
    data_b = df[df['device'] == device_b]['temperature'].tail(5).values

    # التأكد من أن الجهازين لديهما نفس عدد القراءات للمقارنة
    # Ensuring both have the same number of readings for the dot product
    if len(data_a) < 5 or len(data_b) < 5:
        print(f"\nNot enough data to compare {device_a} and {device_b}")
        return None

    # تطبيق معادلة Cosine Similarity: (A . B) / (||A|| * ||B||)
    # Applying the formula
    dot_product = np.dot(data_a, data_b)
    norm_a = np.linalg.norm(data_a)
    norm_b = np.linalg.norm(data_b)
    
    similarity = dot_product / (norm_a * norm_b)
    
    print(f"\n--- Similarity Analysis ---")
    print(f"Cosine Similarity between {device_a} and {device_b}: {similarity:.4f}")
    return similarity

if __name__ == "__main__":
    # قراءة البيانات المنظفة
    # Reading the cleaned data
    if os.path.exists(DATA_FILE):
        df = pd.read_csv(DATA_FILE)
        
        # 1. تحليل عام
        analyze_weather_stats(df)
        
        # 2. حساب التشابه بين جهاز 1 وجهاز 2 (إذا توفرا)
        calculate_cosine_similarity(df, 'device_1', 'device_2')
    else:
        print("Error: Cleaned data file not found. Run cleaner.py first.")