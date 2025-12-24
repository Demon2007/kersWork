# Cafeteria Order System

Система предварительного заказа блюд в студенческой столовой с возможностью просмотра меню, выбора времени и оплаты заказа.

## Технические требования

- Python 3.8+
- Django 4.2+
- Django REST Framework
- SQLite (по умолчанию)

## Установка и запуск

### 1. Клонирование и настройка окружения

```bash
# Клонируйте проект (если через git)
git clone <repository-url>
cd cafeteria

# Создайте виртуальное окружение
python -m venv venv

# Активируйте виртуальное окружение
# На Windows:
venv\Scripts\activate
# На macOS/Linux:
source venv/bin/activate
```

### 2. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 3. Настройка базы данных

```bash
# Выполните миграции
python manage.py migrate

# Загрузите тестовые данные
python manage.py loaddata cafeteria_app/fixtures/data.json

# Создайте суперпользователя для админки
python manage.py createsuperuser
```

### 4. Сборка статических файлов

```bash
python manage.py collectstatic --noinput
```

### 5. Запуск сервера

```bash
python manage.py runserver
```

Сайт будет доступен по адресу: http://127.0.0.1:8000

## Функциональность

### Основные страницы

- **Главная (/)** - краткое описание кафе и популярные блюда
- **Меню (/menu/)** - список всех блюд с фильтрами и поиском
- **Корзина (/cart/)** - управление выбранными блюдами
- **Оформление (/checkout/)** - форма для создания заказа
- **Заказы (/orders/)** - история заказов пользователя
- **Админка (/admin/)** - управление блюдами и заказами

### API Endpoints

- `GET /api/menu/` - получить список блюд
- `GET /api/menu/<id>/` - получить блюдо по ID
- `POST /api/orders/` - создать новый заказ
- `GET /api/orders/` - получить заказы пользователя
- `POST /api/auth/login/` - авторизация
- `POST /api/auth/register/` - регистрация

### Особенности

1. **Корзина** - хранится в localStorage браузера
2. **Фильтры** - по категориям: Блюда, Салаты, Напитки
3. **Поиск** - по названию блюда
4. **Пагинация** - по 8 блюд на страницу
5. **Изображения** - поддержка загрузки файлов и URL
6. **Адаптивный дизайн** - поддержка мобильных устройств

## Админ панель

Для доступа к админке создайте суперпользователя:

```
username: admin
password: your_password
```

### Возможности админа:

- Добавление/редактирование категорий
- Добавление/редактирование блюд с возможностью:
  - Загрузки изображения с компьютера (ImageField)
  - Указания URL изображения (URLField)
  - Автоматический выбор: файл → URL → placeholder
- Просмотр и управление заказами
- Обновление статусов заказов

## Структура проекта

```
cafeteria/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── cafeteria/               # Project settings
│   ├── settings.py         # Django settings
│   ├── urls.py             # Main URL configuration
│   └── wsgi.py             # WSGI configuration
├── cafeteria_app/          # Main application
│   ├── models.py           # Database models
│   ├── views.py            # View functions
│   ├── serializers.py      # DRF serializers
│   ├── admin.py            # Admin configuration
│   ├── api_urls.py         # API URLs
│   ├── urls.py             # App URLs
│   └── fixtures/           # Test data
├── templates/              # HTML templates
│   ├── base.html          # Base template
│   └── cafeteria_app/     # App templates
└── static/                # Static files
    ├── css/style.css      # Custom styles
    ├── js/main.js         # JavaScript logic
    └── images/            # Image placeholders
```

## Модели данных

### Category
- name (CharField) - название категории

### MenuItem
- title (CharField) - название блюда
- description (TextField) - описание
- price (DecimalField) - цена
- category (ForeignKey) - категория
- image_file (ImageField) - изображение из файла
- image_url (URLField) - URL изображения
- is_available (BooleanField) - доступность

### Order
- user (ForeignKey) - пользователь
- customer_name (CharField) - имя клиента
- customer_phone (CharField) - телефон
- pickup_time (DateTimeField) - время получения
- total_price (DecimalField) - общая сумма
- status (CharField) - статус заказа

### OrderItem
- order (ForeignKey) - заказ
- menu_item (ForeignKey) - блюдо
- quantity (IntegerField) - количество
- unit_price (DecimalField) - цена за единицу

## Технологии

- **Backend**: Django 4.2, Django REST Framework
- **Frontend**: HTML5, CSS3, JavaScript (ES6+), Bootstrap 5
- **Database**: SQLite (по умолчанию)
- **Images**: Pillow для обработки изображений

## Разработка

### Добавление новых блюд

1. Зайдите в админку `/admin/`
2. Перейдите в раздел "Блюда"
3. Нажмите "Добавить блюдо"
4. Заполните форму и загрузите изображение или укажите URL

### Изменение времени работы

Время самовывоза генерируется автоматически (ближайшие 2 часа с шагом 15 минут). Для изменения отредактируйте функцию `checkout` в `views.py`.

## Лицензия

Этот проект создан в образовательных целях.