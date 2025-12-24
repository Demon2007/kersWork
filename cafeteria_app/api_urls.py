from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import CategoryViewSet, MenuItemViewSet, OrderViewSet, AuthViewSet, UserOrdersAPIView

router = DefaultRouter()
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'menu-items', MenuItemViewSet, basename='menuitem')
router.register(r'orders', OrderViewSet, basename='orders')
router.register(r'auth', AuthViewSet, basename='auth')

urlpatterns = [
    path('', include(router.urls)),
    path('user/orders/', UserOrdersAPIView.as_view(), name='user-orders'),  # для получения заказов пользователя
]
