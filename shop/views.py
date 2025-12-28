from django.shortcuts import render, get_object_or_404
from .models import Product, Category
from django.core.paginator import Paginator

def product_list(request):
    categories = Category.objects.all()
    products = Product.objects.all()
    return render(request, 'shop/product_list.html', {
        'products': products,
        'categories': categories
    })

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    categories = Category.objects.all()
    return render(request, 'shop/product_detail.html', {
        'product': product,
        'categories': categories
    })

def category_products(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category)
    categories = Category.objects.all()

    return render(request, 'shop/category_products.html', {
        'category': category,
        'products': products,
        'categories': categories
    })

def product_search(request):
    query = request.GET.get('q', '')
    results = Product.objects.filter(name__icontains=query) if query else []

    return render(request, 'shop/product_search.html', {
        'products': results,
        'query': query
    })
def product_filter(request):
    category_slug = request.GET.get('category', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')

    products = Product.objects.all()

    if category_slug:
        products = products.filter(category__slug=category_slug)

    if min_price:
        products = products.filter(price__gte=min_price)

    if max_price:
        products = products.filter(price__lte=max_price)

    categories = Category.objects.all()

    return render(request, 'shop/product_filter.html', {
        'products': products,
        'categories': categories,
        'selected_category': category_slug,
        'min_price': min_price,
        'max_price': max_price,
    })


def product_list(request, category_slug=None):
    category = None
    products = Product.objects.all()
    
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)

    # Pagination: نمایش 6 محصول در هر صفحه
    paginator = Paginator(products, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.all()
    return render(request, 'shop/product_list.html', {
        'category': category,
        'products': page_obj,
        'categories': categories
    })
def product_list(request):
    products = Product.objects.all()
    categories = Category.objects.all()

    # --- دریافت ورودی فیلترها ---
    search = request.GET.get("search")
    category = request.GET.get("category")
    price_min = request.GET.get("min")
    price_max = request.GET.get("max")
    ordering = request.GET.get("order")
    in_stock = request.GET.get("stock")

    # -------------------------------
    if search:
        products = products.filter(name__icontains=search)

    if category:
        products = products.filter(category__slug=category)

    if price_min:
        products = products.filter(price__gte=price_min)

    if price_max:
        products = products.filter(price__lte=price_max)

    if in_stock == "1":
        products = products.filter(stock__gt=0)

    # مرتب‌سازی
    if ordering == "price_asc":
        products = products.order_by("price")
    elif ordering == "price_desc":
        products = products.order_by("-price")
    elif ordering == "newest":
        products = products.order_by("-id")
    elif ordering == "oldest":
        products = products.order_by("id")

    # --- Pagination ---
    paginator = Paginator(products, 12)
    page = request.GET.get("page")
    products = paginator.get_page(page)

    return render(request, "shop/product_list.html", {
        "products": products,
        "categories": categories,
        "paginator": paginator,
        "page_obj": products,
        "is_paginated": products.has_other_pages(),
        "selected_category": category
    })