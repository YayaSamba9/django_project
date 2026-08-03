# from django.shortcuts import render
from rest_framework.decorators import api_view
from .models import Product
from rest_framework.response import Response
from .serializers import ProductSerializer
from django.shortcuts import get_object_or_404
from .filters import ProductFilter

# Create your views here.
@api_view(['GET'])
def get_product(request):
    
    filterset = ProductFilter(
    request.GET,
    queryset=Product.objects.all().order_by('id')
    )
    
    serializer = ProductSerializer(filterset.qs, many = True)
    
    return Response ({"products": serializer.data})

# To show a detail of one product 
@api_view(['GET'])
def get_product_detail(request, id):
    
    product = get_object_or_404(Product, id = id)
    
    serializer = ProductSerializer(product, many = False)
    
    return Response ({"product": serializer.data})