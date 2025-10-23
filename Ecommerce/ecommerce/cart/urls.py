from django.urls import path
from .views import cart_add, cart_detail
from . import views

urlpatterns = [
    path('add/<int:product_id>/', cart_add, name='cart_add'),
    path('', cart_detail, name='cart_detail'),
    path('remove/<int:product_id>/', views.remove_from_cart, name='remove'),
    path('checkout/', views.checkout, name='checkout'),
    path('choose-options/', views.choose_options, name='choose_options'),
]