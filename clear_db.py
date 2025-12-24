#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cafeteria.settings')
django.setup()

from cafeteria_app.models import MenuItem, OrderItem, Order

print('=== Очистка базы данных ===')

# Удаляем все заказы и их элементы
print('Удаляем заказы...')
OrderItem.objects.all().delete()
Order.objects.all().delete()

# Удаляем все блюда
print('Удаляем блюда...')
MenuItem.objects.all().delete()

print('=== Результат ===')
from cafeteria_app.models import Category, MenuItem
print(f'Категории: {Category.objects.count()}')
print(f'Блюда: {MenuItem.objects.count()}')

print('\nКатегории остались:')
for cat in Category.objects.all():
    print(f'- {cat.name}')

print('\n✅ База данных очищена! Теперь можете добавлять блюда через админку.')