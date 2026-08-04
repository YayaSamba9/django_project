from django_filters import rest_framework as filters
from .models import Product


class ProductFilter(filters.FilterSet):
    
    keyword = filters.CharFilter(field_name='name', lookup_expr='icontains')
    mincar = filters.NumberFilter(field_name='price' or 0, lookup_expr='gte')
    maxcar = filters.NumberFilter(field_name='price' or 1000000, lookup_expr='lte')
    
    class Meta:
        model = Product
        fields = ('keyword','category', 'price', 'mincar','maxcar')