from django.contrib import admin
from .models import Category, MenuItem, Order, OrderItem

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['unit_price', 'total_price']
    
    def total_price(self, obj):
        return obj.total_price
    total_price.short_description = 'Стоимость'

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'price', 'is_available']
    list_filter = ['category', 'is_available']
    search_fields = ['title', 'description']
    readonly_fields = ['image_preview']
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'description', 'price', 'category', 'is_available')
        }),
        ('Изображение', {
            'fields': ('image_file', 'image_url', 'image_preview'),
            'classes': ('wide',)
        }),
    )
    
    def image_preview(self, obj):
        if obj.image:
            return f'<img src="{obj.image}" style="width: 100px; height: 100px; object-fit: cover;">'
        return 'Нет изображения'
    image_preview.allow_tags = True
    image_preview.short_description = 'Превью'

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer_name', 'customer_phone', 'status', 'total_price', 'pickup_time', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['customer_name', 'customer_phone']
    readonly_fields = ['total_price', 'created_at', 'updated_at']
    inlines = [OrderItemInline]
    
    fieldsets = (
        ('Информация о заказе', {
            'fields': ('user', 'status', 'total_price')
        }),
        ('Контактная информация', {
            'fields': ('customer_name', 'customer_phone', 'pickup_time')
        }),
        ('Временные метки', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )