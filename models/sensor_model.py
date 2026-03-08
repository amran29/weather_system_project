class SensorRecord:
    """
    Class to represent a single weather sensor reading.
    تمثيل قراءة واحدة لجهاز استشعار الطقس ككائن.
    """

    def __init__(self, timestamp, device, city, temperature, humidity):
        # تهيئة الخصائص الأساسية لكل قراءة
        self.timestamp = timestamp
        self.device = device
        self.city = city
        self.temperature = temperature
        self.humidity = humidity

    def to_dict(self):
        """
        Convert the object to a dictionary for JSON storage.
        تحويل الكائن إلى قاموس ليسهل حفظه في ملف JSON.
        """
        return {
            "timestamp": self.timestamp,
            "device": self.device,
            "city": self.city,
            "temperature": self.temperature,
            "humidity": self.humidity
        }

    def __str__(self):
        # طريقة عرض الكائن عند طباعته
        return f"Record from {self.device} at {self.timestamp} - Temp: {self.temperature}°C"

# رسالة للتأكد من تشغيل الملف بنجاح
print("Sensor model loaded successfully.")