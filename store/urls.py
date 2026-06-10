from django.urls import path
from . import views

urlpatterns = [
path('', views.home, name='home'),
path('product/<int:product_id>/', views.product_detail, name='product_detail'),
path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
path('cart/', views.cart, name='cart'),
path('register/', views.register, name='register'),
path('login/', views.user_login, name='login'),
path('logout/', views.user_logout, name='logout'),
path('checkout/', views.checkout, name='checkout'),
path('place-order/', views.place_order, name='place_order'),
]
