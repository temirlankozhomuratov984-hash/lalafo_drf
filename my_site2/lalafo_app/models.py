from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class Category(models.Model):
    Category_name = models.CharField(max_length=30, unique=True)
    Category_image = models.ImageField(upload_to='Category_photo/')


    def __str__(self):
        return self.Category_name


class Product(models.Model):
    Product_name = models.CharField(max_length=100)
    Product_image = models.ImageField(upload_to='Product_photo')
    price = models.DecimalField(max_digits=10, decimal_places=2 )
    phone_number = PhoneNumberField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    description = models.TextField(blank=True, null=True)
    city = models.CharField(max_length=20)
    Product_type = models.BooleanField()
    created_date = models.DateField(auto_now_add=True, null=True, blank=True)


    def __str__(self):
        return f'{self.Product_name} {self.price}'

