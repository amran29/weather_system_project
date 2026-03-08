import requests
import json

# عنوان الـ API المحلي
# Base URL for the local API
BASE_URL = "http://127.0.0.1:8000"

def get_latest_weather_data():
    """
    Fetches all data from the API and prints summary.
    جلب كل البيانات من الـ API وطباعة ملخص لها.
    """
    print("\n[Requesting all data from API...]")
    
    try:
        # إرسال طلب GET إلى مسار /raw
        # Sending GET request to /raw
        response = requests.get(f"{BASE_URL}/raw")
        
        # التأكد من أن الطلب ناجح (Status Code 200)
        if response.status_code == 200:
            data = response.json()
            print(f"Success! Retrieved {len(data)} records.")
            
            # طباعة أول قراءتين فقط كمثال
            for record in data[:2]:
                print(f"- Device: {record['device']} | Temp: {record['temperature']}°C")
        else:
            print(f"Failed to get data. Status code: {response.status_code}")
            
    except Exception as e:
        print(f"Error connecting to API: {e}")

def get_device_info(device_name):
    """
    Fetches data for a specific device.
    جلب البيانات الخاصة بجهاز معين.
    """
    print(f"\n[Requesting data for {device_name}...]")
    
    try:
        response = requests.get(f"{BASE_URL}/device/{device_name}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Device {device_name} has {len(data)} readings in the database.")
        elif response.status_code == 404:
            print(f"Device {device_name} not found.")
        else:
            print(f"Error: {response.status_code}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    print("--- Weather System Client Started ---")
    
    # 1. طلب كل البيانات
    get_latest_weather_data()
    
    # 2. طلب بيانات جهاز محدد
    get_device_info("device_1")
    
    # 3. طلب بيانات جهاز غير موجود (لتجربة معالجة الأخطاء)
    get_device_info("device_999")