import requests
import sqlite3

# 1. Добавляем через API (можно и напрямую в БД)
url = "http://127.0.0.1:8000/members"

clients = [
    {"full_name": "Анна Смирнова", "phone": "89123456789", "subscription_type": "год", "start_date": "2025-01-15", "price": 12000},
    {"full_name": "Иван Петров", "phone": "89234567890", "subscription_type": "месяц", "start_date": "2025-02-10", "price": 3500},
    {"full_name": "Мария Иванова", "phone": "89345678901", "subscription_type": "год", "start_date": "2025-03-01", "price": 12000},
    {"full_name": "Олег Сидоров", "phone": "89456789012", "subscription_type": "разово", "start_date": "2025-04-05", "price": 500},
    {"full_name": "Елена Ковалёва", "phone": "89567890123", "subscription_type": "месяц", "start_date": "2025-04-20", "price": 3500},
    {"full_name": "Денис Морозов", "phone": "89678901234", "subscription_type": "год", "start_date": "2025-05-01", "price": 12000},
]

for c in clients:
    try:
        resp = requests.post(url, json=c)
        print(f"✅ Добавлен {c['full_name']} → {resp.json()}")
    except Exception as e:
        print(f"❌ Ошибка: {e}")