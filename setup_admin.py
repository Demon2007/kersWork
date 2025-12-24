#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cafeteria.settings')
django.setup()

from django.contrib.auth.models import User
from cafeteria_app.models import Category

# Создаем суперпользователя если его нет
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('✅ Создан суперпользователь: admin / admin123')
else:
    print('ℹ️ Суперпользователь admin уже существует')

print('\n=== Проверка категорий ===')
categories = Category.objects.all()
print(f'Категорий в базе: {categories.count()}')
for cat in categories:
    print(f'- {cat.name} (ID: {cat.id})')

print('\n=== Инструкция по использованию ===')
print('1. Запустите сервер: python manage.py runserver')
print('2. Откройте админку: http://localhost:8000/admin/')
print('3. Войдите как: admin / admin123')
print('4. Добавляйте блюда в разделе "Menu items"')
print('5. Добавленные блюда автоматически появятся в меню на http://localhost:8000/menu/')