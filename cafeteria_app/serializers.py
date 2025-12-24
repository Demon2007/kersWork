from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Category, MenuItem, Order, OrderItem

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class MenuItemSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.IntegerField(write_only=True)
    image = serializers.ReadOnlyField()

    class Meta:
        model = MenuItem
        fields = ['id', 'title', 'description', 'price', 'category', 'category_id', 'image', 'is_available']

class OrderItemSerializer(serializers.ModelSerializer):
    menu_item_title = serializers.CharField(source='menu_item.title', read_only=True)
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = OrderItem
        fields = ['menu_item_title', 'quantity', 'unit_price', 'total_price']

    def get_total_price(self, obj):
        return obj.quantity * obj.unit_price

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = ['id', 'customer_name', 'customer_phone', 'pickup_time', 'status', 'total_price', 'items', 'created_at']

class OrderCreateSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)

    class Meta:
        model = Order
        fields = ['customer_name', 'customer_phone', 'pickup_time', 'items']

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        user = self.context['request'].user

        # Создаем заказ
        order = Order.objects.create(user=user if user.is_authenticated else None, **validated_data)

        # Создаем позиции заказа
        for item_data in items_data:
            menu_item_id = item_data.pop('id')  # <-- используем id из фронтенда
            menu_item = MenuItem.objects.get(id=menu_item_id)
            OrderItem.objects.create(
                order=order,
                menu_item=menu_item,
                unit_price=menu_item.price,
                quantity=item_data.get('quantity', 1)
            )

        # Считаем total_price
        total_price = sum([oi.unit_price * oi.quantity for oi in order.items.all()])
        order.total_price = total_price
        order.save()

        return order

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'first_name', 'last_name']

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User.objects.create_user(**validated_data)
        user.set_password(password)
        user.save()
        return user
