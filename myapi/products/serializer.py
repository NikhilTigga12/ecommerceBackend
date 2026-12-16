from myapp.models import *
from rest_framework import serializers

class ProductCategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = ProductCategory
        fields = [
            "id",
            "name",
            "description"
        ]



class FeaturedProductsSerializer(serializers.ModelSerializer):

    class Meta:
          models = Product
          fields = "__all__"

class BestSellerProducts(serializers.ModelSerializer):

     class Meta:
          models = Product
          fields = "__all__"
          