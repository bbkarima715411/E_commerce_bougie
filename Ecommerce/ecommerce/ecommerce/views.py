from django.shortcuts import render
from products.models import Product  # Assure-toi d'importer le modèle Product

# Cette fonction est pour la liste des produits (produit_list).
def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/product_list.html', {'products': products})
