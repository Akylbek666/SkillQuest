from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('shop/', views.shop, name='shop'),
    path('shop/buy/<int:pk>/', views.buy_item, name='buy_item'),
    path('inventory/', views.inventory, name='inventory'),
    path('inventory/equip/<int:pk>/', views.equip_item, name='equip_item'),
    path('inventory/avatar/', views.set_avatar, name='set_avatar'),
]