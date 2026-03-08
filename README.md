# Smart Weather Monitoring System

**Author:** Amran Al-gaafari

---

## 📝 Project Overview | نظرة عامة على المشروع
This is an end-to-end **Data Engineering** project that simulates a real-world weather monitoring system. It generates synthetic sensor data, processes it through a cleaning pipeline, stores it in a relational database (PostgreSQL), and serves it via a REST API.

هذا المشروع هو تطبيق متكامل لهندسة البيانات يحاكي نظام حقيقي لمراقبة الطقس. يقوم بتوليد بيانات وهمية، تنظيفها، تخزينها في قاعدة بيانات، ثم عرضها عبر واجهة برمجة تطبيقات (API).

---

## 📂 Project Structure | هيكل المشروع

```text
weather_system_project/
├── data/
│   ├── incoming/          # Raw JSON files from sensors
│   └── cleaned/           # Cleaned CSV data
├── generator/
│   └── generator.py       # Simulates sensors using Faker & Schedule
├── models/
│   └── sensor_model.py    # OOP representation of sensor data
├── pipeline/
│   ├── reader.py          # Reads raw JSON files
│   ├── cleaner.py         # Cleans data using Pandas
│   └── loader.py          # Loads data to PostgreSQL
├── database/
│   ├── db.py              # PostgreSQL connection logic
│   └── schema.sql         # SQL table definitions
├── api/
│   └── main.py            # FastAPI server to serve data
├── analysis/
│   └── similarity.py      # Mathematical analysis using Numpy
├── notebooks/
│   └── data_cleaning.ipynb # Interactive data exploration
├── config/
│   └── config.json        # Project configurations
├── main.py                # Client-side script using Requests
└── requirements.txt       # Project dependencies
## 🛠 Technologies Used | التقنيات المستخدمة
*   **Python (OOP & Modules):** التنظيم البرمجي وهيكلة الكود.
*   **Faker & Random:** توليد قراءات طقس وهمية.
*   **Schedule:** أتمتة عملية توليد البيانات كل ثانية.
*   **Pandas:** معالجة وتنظيف البيانات وتحويلها لجداول.
*   **Numpy:** التحليل الإحصائي وحساب تشابه الـ Cosine.
*   **PostgreSQL & psycopg2:** تخزين البيانات في قاعدة بيانات علائقية.
*   **FastAPI & Uvicorn:** إنشاء روابط (Endpoints) لعرض البيانات.
*   **Requests:** برنامج عميل لطلب البيانات من الـ API.

---

## ⚙️ How it Works | كيف يعمل النظام
1.  **Generation Phase:** `generator.py` creates JSON files representing sensor readings.
2.  **Processing Phase:** `cleaner.py` removes duplicates and handles missing values.
3.  **Storage Phase:** `loader.py` inserts records into **PostgreSQL**.
4.  **Analysis Phase:** `similarity.py` calculates similarity between devices using **Numpy**.
5.  **Serving Phase:** `api/main.py` starts a server to serve JSON data.
6.  **Client Phase:** `main.py` pulls and displays data using the **Requests** library.

---

## 🚀 Setup Instructions | تعليمات التشغيل

### 1. Install Dependencies
```bash
pip install -r requirements.txt