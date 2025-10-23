from .models import Product
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import logout
from django.shortcuts import render, get_object_or_404

def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/product_list.html', {'products': products})

def user_register(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        # Vérification que les mots de passe correspondent
        if password != confirm_password:
            messages.error(request, "Les mots de passe ne correspondent pas.")
            return redirect('user_register')

        # Création de l'utilisateur
        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)  # Connecte automatiquement l'utilisateur
        return redirect('product_list')  # Redirige vers la page des produits

    return render(request, 'user/register.html')

# Vue pour la connexion
def user_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('product_list')  # Redirige vers la page des produits
        else:
            messages.error(request, "Nom d'utilisateur ou mot de passe incorrect.")
            return redirect('user_login')

    return render(request, 'user/login.html')

def user_logout(request):
    logout(request)
    return redirect('/')

def candle_detail(request, candle_id):
    # Récupère la bougie en fonction de son ID
    candle = get_object_or_404(Product, id=candle_id)
    return render(request, 'candle_detail.html', {'candle': candle})

def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/product_list.html', {'products': products})

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'products/product_detail.html', {'product': product})