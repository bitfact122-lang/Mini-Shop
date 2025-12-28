from django.shortcuts import redirect, render, get_object_or_404
from shop.models import Product
from django.contrib.auth.decorators import login_required

def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})

    if not isinstance(cart, dict):
        cart = {}

    product_id = str(product_id)
    cart[product_id] = cart.get(product_id, 0) + 1

    request.session['cart'] = cart
    # اصلاح شده: namespace اضافه شد
    return redirect('cart:cart_detail')


def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})

    product_id = str(product_id)
    if product_id in cart:
        del cart[product_id]

    request.session['cart'] = cart
    return redirect('cart:cart_detail')


def update_cart(request, product_id, quantity):
    cart = request.session.get('cart', {})

    product_id = str(product_id)
    if quantity > 0:
        cart[product_id] = quantity
    else:
        cart.pop(product_id, None)

    request.session['cart'] = cart
    return redirect('cart:cart_detail')


def cart_detail(request):
    cart = request.session.get('cart', {})

    products = []
    total = 0

    for product_id, qty in cart.items():
        product = get_object_or_404(Product, id=product_id)
        product.quantity = qty
        product.total_price = qty * product.price
        total += product.total_price
        products.append(product)

    return render(request, 'cart_detail.html', {
        'cart_products': products,
        'total': total
    })


@login_required
def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('cart:cart_detail')  # اصلاح شد

    # ثبت سفارش مرحله 8
    return render(request, 'checkout.html')
