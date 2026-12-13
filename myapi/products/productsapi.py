

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.permissions import IsAuthenticated
from myapp.models import *
from .serializer import * 

class ProductCategoryListAPI(APIView):

    permission_classes = [AllowAny]

    def get(self, request):

        categories = ProductCategory.objects.all().order_by("id")

        serializer = ProductCategorySerializer(
            categories,
            many=True
        )

        return Response({
            "status": True,
            "message": "Product categories fetched successfully.",
            "count": categories.count(),
            "data": serializer.data
        }, status=status.HTTP_200_OK)



class FeaturedCategoryAPI(APIView):
    permission_classes = [IsAuthenticated]

    def get(self,request):
        category = ProductCategory.objects.filter(tagnameis = 'feature').order_by("id")
        serializer = ProductCategorySerializer(category,many=True)

        return Response({
            "status":True,
            "count":category.count(),
            "data":serializer.data,

        },status=status.HTTP_200_ok)


class FeaturedProductAPI(APIView):
    permission_classes =[IsAuthenticated]

    def get(self,request):
        fearured_product =  Product.objects.select_related(category__tagname = "feature").select_related("category")

        serializer = FeaturedProductsSerializer(fearured_product,many = True)

        return Response({
            "status":True,
            "count":fearured_product.count(),
            "data":serializers.data,
        },status=status.HTTP_200_OK)

    
    