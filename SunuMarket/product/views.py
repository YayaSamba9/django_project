# from django.shortcuts import render
from rest_framework.decorators import api_view
from .models import Product
from rest_framework.response import Response
from .serializers import ProductSerializer
from django.shortcuts import get_object_or_404
from .filters import ProductFilter
from rest_framework.pagination import PageNumberPagination
# Create your views here.
@api_view(['GET'])
def get_product(request):
    
    filterset = ProductFilter(
    request.GET,
    queryset=Product.objects.all().order_by('id')
    )
    count = filterset.qs.count()
    nbpagipage = 5
    paginator = PageNumberPagination()
    paginator.page_size = nbpagipage
    
    queryset = paginator.paginate_queryset(filterset.qs, request)
    
    serializer = ProductSerializer(queryset, many = True)
    
    return Response ({
        "count": count,
        "nbpagipage" : nbpagipage,
        "products": serializer.data})

# To show a detail of one product 
@api_view(['GET'])
def get_product_detail(request, id): 
        
    product = get_object_or_404(Product, id = id)
    
    serializer = ProductSerializer(product, many = False)
    
    return Response ({"product": serializer.data})