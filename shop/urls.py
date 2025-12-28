from django.urls import path
from . import views

app_name = 'shop'   # بسیار مهم !!!

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('category/<slug:slug>/', views.category_products, name='category_products'),
    path('search/', views.product_search, name='product_search'),
    path('filter/', views.product_filter, name='product_filter'),
]
