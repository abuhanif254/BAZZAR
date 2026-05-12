from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('shop/', views.shop, name='shop'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('category/<slug:slug>/', views.category_products, name='category'),
    path('search/', views.search_products, name='search'),
]
