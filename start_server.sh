#!/bin/bash

echo "🚀 Запуск системы заказа еды в столовой"
echo "======================================="

# Переход в папку проекта
cd /workspace

# Активация виртуального окружения
echo "📦 Активация виртуального окружения..."
source venv/bin/activate

# Проверка миграций
echo "🗄️ Проверка базы данных..."
python manage.py migrate --check

# Запуск сервера
echo "🌐 Запуск сервера на http://localhost:8000"
echo "📝 Для остановки нажмите Ctrl+C"
echo ""
python manage.py runserver 8000