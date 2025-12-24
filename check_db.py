#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cafeteria.settings')
django.setup()

from cafeteria_app.models import Category, MenuItem

print('=== Текущее состояние базы данных ===')
print(f'Категории: {Category.objects.count()}')
print(f'Блюда: {MenuItem.objects.count()}')

if MenuItem.objects.count() > 0:
    print('\nТекущие блюда:')
    for item in MenuItem.objects.all():
        print(f'- {item.title} ({item.category.name}) - {item.price}₽')
        
if Category.objects.count() > 0:
    print('\nКатегории:')
    for cat in Category.objects.all():
        print(f'- {cat.name}')