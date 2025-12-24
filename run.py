#!/usr/bin/env python
"""
Скрипт для быстрого запуска системы заказа еды
"""

import os
import sys
import subprocess

def main():
    print("🚀 Система заказа еды в столовой")
    print("=" * 40)
    
    # Проверяем, что мы в правильной папке
    if not os.path.exists('manage.py'):
        print("❌ Ошибка: Файл manage.py не найден!")
        print("Убедитесь, что вы в папке проекта /workspace")
        sys.exit(1)
    
    # Проверяем виртуальное окружение
    venv_path = 'venv/bin/activate'
    if os.path.exists(venv_path):
        print("✅ Виртуальное окружение найдено")
    else:
        print("⚠️ Виртуальное окружение не найдено, создаю...")
        subprocess.run([sys.executable, '-m', 'venv', 'venv'], check=True)
        print("✅ Виртуальное окружение создано")
    
    # Активируем окружение и запускаем сервер
    print("\n🌐 Запуск сервера...")
    print("📝 Админка: http://localhost:8000/admin/ (admin / admin123)")
    print("🍽️ Меню: http://localhost:8000/menu/")
    print("\nДля остановки нажмите Ctrl+C\n")
    
    # Запускаем сервер
    activate_cmd = f"source venv/bin/activate && python manage.py runserver"
    os.system(activate_cmd)

if __name__ == "__main__":
    main()