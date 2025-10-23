from django.urls import path
from .views import product_list, user_login, user_register  # Importation correcte des vues
from . import views
from django.contrib.auth import views as auth_views
urlpatterns = [
    path('', product_list, name='product_list'),  # Page des produits
    path('register/', views.user_register, name='user_register'),
    path('login/', views.user_login, name='user_login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('bougie/<int:candle_id>/', views.candle_detail, name='candle_detail'),
        path('', views.product_list, name='product_list'),  # Liste des produits
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),  # Détail d'un produit
]

