

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny

from myapp.models import *
from .serializer import ProductCategorySerializer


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