from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from shop.models import Product
from .models import Order, OrderItem
from .forms import OrderCreateForm
from django.core.mail import send_mail


@login_required
def checkout(request):
    cart = request.session.get('cart', {})

    if not cart:
        return redirect('shop:product_list')

    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.total_price = sum(
                Product.objects.get(id=int(pid)).price * qty
                for pid, qty in cart.items()
            )
            order.save()
            
            subject = f"Order Confirmation #{order.id}"
            message = (
                f"Dear {order.first_name},\n\n"
                f"Thank you for your order!\n"
                f"Order ID: {order.id}\n"
                f"Total: {order.total_price} Toman\n\n"
                f"We will process your order soon."
            )
            send_mail(subject, message, None, [order.email])


            # ذخیره آیتم‌ها
            for pid, qty in cart.items():
                product = get_object_or_404(Product, id=int(pid))
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    price=product.price,
                    quantity=qty
                )

                # کم کردن موجودی
                product.stock -= qty
                product.save()

            # خالی کردن سبد
            request.session['cart'] = {}

            return redirect('orders:order_success', order_id=order.id)

    else:
        form = OrderCreateForm()

    return render(request, 'orders/checkout.html', {'form': form})


@login_required
def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'orders/order_success.html', {'order': order})


@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created')
    return render(request, 'orders/order_history.html', {'orders': orders})
