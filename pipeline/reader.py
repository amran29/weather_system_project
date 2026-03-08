import os
import json
import glob
import pandas as pd

# تحديد مسار المجلد الذي يحتوي على الملفات المولدة
# Path to the directory containing incoming JSON files
INPUT_DIR = "data/incoming"

def read_all_json_files():
    """
    Reads all JSON files from the incoming directory and returns a Pandas DataFrame.
    قراءة جميع ملفات JSON من المجلد وتحويلها إلى جدول بيانات (DataFrame).
    """
    
    # البحث عن جميع الملفات التي تنتهي بـ .json في المجلد
    # Finding all .json files in the directory
    json_files = glob.glob(os.path.join(INPUT_DIR, "*.json"))

    if not json_files:
        print("No files found to read.")
        return pd.DataFrame()

    data_list = []

    # قراءة كل ملف على حدة وإضافته للقائمة
    # Iterating through each file and loading its content
    for file_path in json_files:
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)
                data_list.append(data)
        except Exception as e:
            print(f"Error reading file {file_path}: {e}")

    # تحويل القائمة الكاملة إلى DataFrame (جدول)
    # Converting the list of dictionaries to a Pandas DataFrame
    df = pd.DataFrame(data_list)
    
    print(f"Successfully read {len(data_list)} files into a DataFrame.")
    return df

if __name__ == "__main__":
    # اختبار الكود بشكل منفرد
    # Testing the reader logic
    test_df = read_all_json_files()
    if not test_df.empty:
        print("\n--- Preview of Data ---")
        print(test_df.head()) # عرض أول 5 صفوف