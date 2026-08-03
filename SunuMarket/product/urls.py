from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.get_product, name='products'),
    path('products/<str:id>/', views.get_product_detail, name='product_detail')
    
]
