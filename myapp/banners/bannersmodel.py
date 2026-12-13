from django.db import models
from myapp.models import ProductCategoryTags
# Create your models here.
from django.conf import settings
from django.contrib.auth.models import AbstractUser


class Banners(models.Model):
    banner_name = models.CharField(max_length=200,)
    banner_tag = models.ForeignKey(ProductCategoryTags, on_delete=models.SET_NULL , null=True)

    valid_from = models.DateField()

    valid_to = models.DateField()

    is_activate = models.BooleanField(default=True)

    created_by  = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.SET_NULL, related_name="banners" , null= True)

    created_at = models.DateTimeField(auto_now_add=True)


class BannerImages(models.Model):
    banneris = models.ForeignKey(Banners,on_delete=models.CASCADE,related_name="banner_images" )

    banner_image = models.ImageField(upload_to="banner_images")

    create_at = models.DateTimeField(auto_now_add=True)