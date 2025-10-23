from django.shortcuts import redirect, render
from .models import CartItem
from products.models import Product
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt

def cart_add(request, product_id):
    product = Product.objects.get(id=product_id)
    cart_item, created = CartItem.objects.get_or_create(product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('cart_detail')

def cart_detail(request):
    cart_items = CartItem.objects.all()
    total = sum(item.product.price * item.quantity for item in cart_items)
    return render(request, 'cart/cart_detail.html', {'cart_items': cart_items, 'total': total})

def remove_from_cart(request, product_id):
    # Tenter de récupérer l'article du panier
    try:
        cart_item = CartItem.objects.get(product_id=product_id)
        cart_item.delete()  # Supprimer l'article du panier
    except CartItem.DoesNotExist:
        pass  # Si l'article n'existe pas, ne rien faire

    # Rediriger vers la page du détail du panier
    return redirect('cart_detail')

def checkout(request):
    payment_method = request.session.get('payment_method', 'Non spécifié')
    shipping_method = request.session.get('shipping_method', 'Non spécifié')

    return render(request, 'cart/checkout_success.html', {
        'payment_method': payment_method,
        'shipping_method': shipping_method,
    })

    # Si ce n'est pas une requête POST, retour au panier
    return redirect('cart_detail')

@csrf_exempt
def choose_options(request):
    if request.method == "POST":
        payment_method = request.POST.get("payment_method")
        shipping_method = request.POST.get("shipping_method")

        # Enregistre ces choix dans la session ou la base de données
        request.session['payment_method'] = payment_method
        request.session['shipping_method'] = shipping_method

        # Redirige vers la page de confirmation
        return redirect('checkout')

    return render(request, 'cart/choose_options.html')
