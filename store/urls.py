from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('favorite/<int:product_id>/', views.toggle_favorite, name='toggle_favorite'),
    path('profile/', views.profile, name='profile'),
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    
    
    path('checkout/', views.checkout, name='checkout'),
]