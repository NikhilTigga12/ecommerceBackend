from django.urls import path
from .useraccountapi.userregister import *
from .products.productsapi import *
urlpatterns = [

    path('userregister/',UserRegisterView.as_view(), name = "userregister"),
    path('userLogin/',UserLogin.as_view(),name="userLogin"),
    path("product-category-list/", ProductCategoryListAPI.as_view(),name="product-category-list"),

    path("featured_category_list/",FeaturedCategoryAPI.as_view(),name="featured_category_list"),

    path("best_seller_product/",BestsellerProductAPI.as_view(),name="bestsellerProduct"),

    path("product-details-by-category/<int:category_id>/product/", ProductDetailsbyCategory.as_view(), name="productDetails"),

]