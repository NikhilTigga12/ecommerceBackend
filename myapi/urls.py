from django.urls import path
from .useraccountapi.userregister import *
from .products.productsapi import *
urlpatterns = [

    path('userregister/',UserRegisterView.as_view(), name = "userregister"),
    path('userLogin/',UserLogin.as_view(),name="userLogin"),
    path("product-category-list/", ProductCategoryListAPI.as_view(),name="product-category-list"),
]