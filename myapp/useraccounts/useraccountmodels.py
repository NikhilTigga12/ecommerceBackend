
from django.db import models

# Create your models here.
from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.utils import timezone


from django.core.validators import MinValueValidator
from decimal import Decimal



class User(AbstractUser):
    # ==========================================
    # ROLES
    # ==========================================
    USER = "user"
    SUPERADMIN = "super_admin"
    SELLER = "seller"
    
    ROLE_CHOICES = (
        (USER, "User"),
        (SUPERADMIN, "Super Admin"),
        (SELLER, "Seller"),
      
    )

    # ==========================================
    # USER INFORMATION
    # ==========================================

    full_name = models.CharField(
        max_length=255
    )
    
    email = models.EmailField(
        unique=True,
        null=True,
        blank=True
    )
    phone = models.CharField(
        max_length=15,
        unique=False,
        blank=True,
    )

    profile_image = models.ImageField(
        upload_to="profiles/",
        blank=True,
        null=True
    )
    # ==========================================
    # ROLE
    # ==========================================

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default=USER
    )
    # ==========================================
    # STATUS
    # ==========================================

    is_active = models.BooleanField(
        default=True
    )

    # ==========================================
    # TIMESTAMPS
    # ==========================================

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.full_name} ({self.role})"
    

class UserProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile"
    )
    address = models.TextField(
        blank=True,
        null=True
    )
    city = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )
    state = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )
    country = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )
    postal_code = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    def __str__(self):
        return f"Profile of {self.user.full_name}"



class ProductCategoryTags(models.Model):
     tagname = models.CharField(max_length =100, unique=True)
     def __str__(self):
         return self.name


class ProductCategory(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True
    )
    tagnameis = models.ForeignKey(ProductCategoryTags, on_delete=models.SET_NULL , null=True, blank=True)
    description = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(
        max_length=255
    )
    description = models.TextField(
        blank=True,
        null=True
    )
    discount = models.DecimalField(max_digits=10,decimal_places=2, null=True, blank=True)
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))]
    )
    category = models.ForeignKey(
        ProductCategory,
        on_delete=models.CASCADE,
        related_name="products"
    )
    seller = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="products"
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )
    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.name


class ProductImages(models.Model):
    product_image = models.ImageField(upload_to="product_images/", null=True , blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    