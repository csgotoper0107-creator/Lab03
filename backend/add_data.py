import requests
url = "http://127.0.0.1:8000/members"

clients = [
    {"full_name": "Анна Смирнова", "phone": "89123456789", "subscription_type": "год", "start_date": "2025-01-15"},
    {"full_name": "Иван Петров", "phone": "89234567890", "subscription_type": "месяц", "start_date": "2025-02-10"},
    {"full_name": "Мария Иванова", "phone": "89345678901", "subscription_type": "год", "start_date": "2025-03-01"},
    {"full_name": "Олег Сидоров", "phone": "89456789012", "subscription_type": "разово", "start_date": "2025-04-05"},
    {"full_name": "Елена Ковалёва", "phone": "89567890123", "subscription_type": "месяц", "start_date": "2025-04-20"},
    {"full_name": "Денис Морозов", "phone": "89678901234", "subscription_type": "год", "start_date": "2025-05-01"}
]

for c in clients:
    try:
        resp = requests.post(url, json=c)
        print(f"✅ Добавлен {c['full_name']} → {resp.json()}")
    except Exception as e:
        print(f"❌ Ошибка: {e}")