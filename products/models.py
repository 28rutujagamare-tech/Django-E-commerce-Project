from django.db import models
from shopkeeper.models import Shopkeeper
from django.conf import settings
from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Size(models.Model):
    size_name = models.CharField(max_length=50)

    def __str__(self):
        return self.size_name


class Product(models.Model):
    products_id=models.AutoField(primary_key=True)
    products_name=models.CharField(max_length=50)
    products_desc=models.TextField(max_length=150)
    products_image=models.ImageField(upload_to='products/',blank=True,null=True)  
    back_image=models.ImageField(upload_to='back_image',blank=True,null=True)
    side_image=models.ImageField(upload_to='side_image',blank=True,null=True)
    zoom_image=models.ImageField(upload_to='zoom_image',blank=True,null=True)
    products_price=models.FloatField()
    category=models.CharField(max_length=50,blank=True,null=True)
    size = models.ManyToManyField(Size, blank=True)
    shopkeeper=models.ForeignKey(
        Shopkeeper,
        on_delete=models.CASCADE,
        related_name='products',
        null=True,
        blank=True
    )
    def __str__(self):
        return self.products_name
    
class CustomerProfile(models.Model):

    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]

    user = models.OneToOneField(User,on_delete=models.CASCADE,related_name='customer_profile')
    gender = models.CharField(max_length=1,choices=GENDER_CHOICES,blank=True,null=True)
    address = models.TextField(max_length=100)
    def __str__(self):
        return self.user.email

class Order(models.Model):
    user = models.ForeignKey(
    settings.AUTH_USER_MODEL,
    on_delete=models.CASCADE,
    related_name='orders',
    null=True,
    blank=True
    )
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    razorpay_order_id = models.CharField(max_length=100, blank=True, null=True)
    razorpay_payment_id = models.CharField(
        max_length=100, blank=True, null=True
    )
    payment_status = models.CharField(
        max_length=20, default="pending"
    )

    def __str__(self):
        return f"Order {self.id} by {self.user}"
