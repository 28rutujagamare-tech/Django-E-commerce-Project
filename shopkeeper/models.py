from django.db import models

# Create your models here.
class Shopkeeper(models.Model):
    shopkeeper_id=models.AutoField(primary_key=True)
    Sname=models.TextField(max_length=50)
    Ownername=models.TextField(max_length=50,default='unknown')
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    gender=models.CharField(max_length=1,choices=GENDER_CHOICES,blank=True,null=True)
    Shopaddress=models.TextField(max_length=100)
    email = models.EmailField(max_length=50, null=True, blank=True)
    password=models.CharField(max_length=130)
     
    def __str__(self):
        return self.Sname