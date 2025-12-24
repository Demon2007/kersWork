from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class Category(models.Model):
    name = models.CharField('Название категории', max_length=100)
    
    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
    
    def __str__(self):
        return self.name

class MenuItem(models.Model):
    title = models.CharField('Название блюда', max_length=200)
    description = models.TextField('Описание')
    price = models.DecimalField('Цена', max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='menu_items', verbose_name='Категория')
    image_file = models.ImageField('Изображение (файл)', upload_to='menu_images/', blank=True, null=True)
    image_url = models.URLField('Изображение (URL)', blank=True, null=True)
    is_available = models.BooleanField('Доступно', default=True)
    created_at = models.DateTimeField('Создано', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Блюдо'
        verbose_name_plural = 'Блюда'
        ordering = ['title']
    
    def __str__(self):
        return self.title
    
    @property
    def image(self):
        """Возвращает URL изображения: файл -> URL -> placeholder"""
        if self.image_file:
            return self.image_file.url
        elif self.image_url:
            return self.image_url
        else:
            return '/static/images/placeholder.jpg'

class Order(models.Model):
    STATUS_PENDING = 'PENDING'
    STATUS_PREPARING = 'PREPARING'
    STATUS_READY = 'READY'
    STATUS_COMPLETED = 'COMPLETED'
    STATUS_CANCELLED = 'CANCELLED'
    
    STATUS_CHOICES = [
        (STATUS_PENDING, 'Ожидает'),
        (STATUS_PREPARING, 'Готовится'),
        (STATUS_READY, 'Готово'),
        (STATUS_COMPLETED, 'Завершен'),
        (STATUS_CANCELLED, 'Отменен'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders', verbose_name='Пользователь')
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
    total_price = models.DecimalField('Общая стоимость', max_digits=10, decimal_places=2)
    customer_name = models.CharField('Имя клиента', max_length=100)
    customer_phone = models.CharField('Телефон клиента', max_length=20)
    pickup_time = models.DateTimeField('Время самовывоза')
    created_at = models.DateTimeField('Создано', auto_now_add=True)
    updated_at = models.DateTimeField('Обновлено', auto_now=True)
    
    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-created_at']
    
    def __str__(self):
        return f'Заказ #{self.id} - {self.customer_name}'

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name='Заказ')
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE, verbose_name='Блюдо')
    quantity = models.PositiveIntegerField('Количество', default=1, validators=[MinValueValidator(1)])
    unit_price = models.DecimalField('Цена за единицу', max_digits=10, decimal_places=2)
    
    class Meta:
        verbose_name = 'Позиция заказа'
        verbose_name_plural = 'Позиции заказов'
    
    def __str__(self):
        return f'{self.menu_item.title} x {self.quantity}'
    
    @property
    def total_price(self):
        return self.quantity * self.unit_price