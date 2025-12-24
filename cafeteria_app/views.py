from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from django.utils import timezone
from datetime import datetime, timedelta
import json

from .models import MenuItem, Category, Order

def home(request):
    """Главная страница"""
    categories = Category.objects.all()
    featured_items = MenuItem.objects.filter(is_available=True)[:6]  # 6 случайных блюд
    return render(request, 'cafeteria_app/home.html', {
        'categories': categories,
        'featured_items': featured_items,
    })

def menu(request):
    """Страница меню с фильтрами"""
    categories = Category.objects.all()
    category_id = request.GET.get('category')
    search_query = request.GET.get('search', '')
    
    menu_items = MenuItem.objects.filter(is_available=True)
    
    if category_id:
        menu_items = menu_items.filter(category_id=category_id)
    
    if search_query:
        menu_items = menu_items.filter(title__icontains=search_query)
    
    # Пагинация (по 8 блюд на страницу)
    from django.core.paginator import Paginator
    paginator = Paginator(menu_items, 8)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'cafeteria_app/menu.html', {
        'page_obj': page_obj,
        'categories': categories,
        'current_category': category_id,
        'search_query': search_query,
    })

def menu_item_detail(request, id):
    """Детальная страница блюда"""
    menu_item = get_object_or_404(MenuItem, id=id, is_available=True)
    related_items = MenuItem.objects.filter(
        category=menu_item.category, 
        is_available=True
    ).exclude(id=id)[:4]
    
    return render(request, 'cafeteria_app/menu_item_detail.html', {
        'menu_item': menu_item,
        'related_items': related_items,
    })

def cart(request):
    """Страница корзины"""
    return render(request, 'cafeteria_app/cart.html')

def checkout(request):
    """Страница оформления заказа"""
    if request.method == 'POST':
        # Здесь будет обработка формы заказа через JavaScript
        pass
    
    # Генерируем доступные времена (ближайшие 2 часа с шагом 15 минут)
    now = timezone.now()
    available_times = []
    for i in range(8):  # 2 часа = 8 * 15 минут
        time_slot = now + timedelta(minutes=15 * (i + 1))
        available_times.append(time_slot.strftime('%H:%M'))
    
    return render(request, 'cafeteria_app/checkout.html', {
        'available_times': available_times,
    })

@login_required
def orders(request):
    """История заказов пользователя"""
    user_orders = Order.objects.filter(user=request.user)
    return render(request, 'cafeteria_app/orders.html', {
        'orders': user_orders,
    })

@require_POST
@csrf_exempt
def add_to_cart(request):
    """API для добавления в корзину (для AJAX)"""
    try:
        data = json.loads(request.body)
        item_id = data.get('item_id')
        quantity = data.get('quantity', 1)
        
        menu_item = get_object_or_404(MenuItem, id=item_id, is_available=True)
        
        return JsonResponse({
            'success': True,
            'message': f'{menu_item.title} добавлен в корзину',
            'item': {
                'id': menu_item.id,
                'title': menu_item.title,
                'price': str(menu_item.price),
                'image': menu_item.image,
            }
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': 'Ошибка при добавлении в корзину'
        }, status=400)

@require_POST
@csrf_exempt
def create_order(request):
    """API для создания заказа"""
    try:
        data = json.loads(request.body)
        
        customer_name = data.get('customer_name')
        customer_phone = data.get('customer_phone')
        pickup_time_str = data.get('pickup_time')
        items = data.get('items', [])
        
        if not all([customer_name, customer_phone, pickup_time_str, items]):
            return JsonResponse({
                'success': False,
                'message': 'Заполните все поля'
            }, status=400)
        
        # Преобразуем время
        pickup_time = datetime.fromisoformat(pickup_time_str.replace('Z', '+00:00'))
        
        # Вычисляем общую стоимость
        total_price = 0
        for item_data in items:
            menu_item = MenuItem.objects.get(id=item_data['id'])
            total_price += menu_item.price * item_data['quantity']
        
        # Создаем заказ
        order = Order.objects.create(
            user=request.user if request.user.is_authenticated else None,
            customer_name=customer_name,
            customer_phone=customer_phone,
            pickup_time=pickup_time,
            total_price=total_price,
            status='PENDING'
        )
        
        # Создаем позиции заказа
        for item_data in items:
            menu_item = MenuItem.objects.get(id=item_data['id'])
            from .models import OrderItem
            OrderItem.objects.create(
                order=order,
                menu_item=menu_item,
                quantity=item_data['quantity'],
                unit_price=menu_item.price
            )
        
        return JsonResponse({
            'success': True,
            'order_id': order.id,
            'message': 'Заказ успешно создан'
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': 'Ошибка при создании заказа'
        }, status=400)

@login_required
@require_POST
@csrf_exempt
def update_order_status(request, order_id):
    """API для обновления статуса заказа (для админа)"""
    if not request.user.is_staff:
        return JsonResponse({
            'success': False,
            'message': 'Недостаточно прав'
        }, status=403)
    
    try:
        data = json.loads(request.body)
        new_status = data.get('status')
        
        order = get_object_or_404(Order, id=order_id)
        
        if new_status not in dict(Order.STATUS_CHOICES):
            return JsonResponse({
                'success': False,
                'message': 'Неверный статус'
            }, status=400)
        
        order.status = new_status
        order.save()
        
        return JsonResponse({
            'success': True,
            'message': 'Статус обновлен'
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': 'Ошибка при обновлении статуса'
        }, status=400)