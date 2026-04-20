from django.db import models
from django.contrib.auth.models import User
from django.apps import apps  # Import this to use dynamic model lookup
from django.shortcuts import redirect
from django.views.generic import DetailView

# from django import forms
# from django.apps import apps

# Create your models here.

class Products(models.Model):
    title=models.CharField(max_length=100)
    author=models.CharField(max_length=100)
    description=models.CharField(max_length=500)
    price=models.IntegerField()
    rating = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)
    image=models.ImageField(upload_to="product_images")
    options=(
        ("Action and Adventure","Action and Adventure"),
        ("Horror","Horror"),
        ("Mystery","Mystery"),
        ("Romance","Romance"),
        ("Trading and Finance","Trading and Finance"),
        ("History","History"),
        ("Fictions","Fictions"),
        ("Short stories","Short stories"),
        ("Motivation","Motivation"),
        ("Religious","Religious"),
    )
    category=models.CharField(max_length=100,choices=options)
    stock = models.IntegerField(default=0)  # Number of products in stock

    

    def __str__(self):
        return self.title

class Cart(models.Model):
    product=models.ForeignKey(Products,on_delete=models.CASCADE)
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    datetime=models.DateTimeField(auto_now_add=True)
    quantity=models.IntegerField(default=1)



class Orders(models.Model):
    product=models.ForeignKey(Products,on_delete=models.CASCADE)
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    datetime=models.DateTimeField(auto_now_add=True)
    quantity=models.IntegerField()
    options=(
        ("OrderPlaced","OrderPlaced"),
        ("Shipped","Shipped"),
        ("OutForDelivery","OutForDelivery"),
        ("Delivered","Delivered"),
        ("Cancelled","Cancelled"),
    )
    status=models.CharField(max_length=100,default="OrderPlaced",choices=options)

      # New fields for shipping
    shipping_address = models.TextField(null=True, blank=True)
    delivery_type = models.CharField(max_length=50, choices=[('standard', 'Standard'), ('express', 'Express')], null=True, blank=True)
    phone_number = models.CharField(max_length=15, null=True, blank=True)
    # status = models.CharField(max_length=50, choices=options, default='OrderPlaced')

    def __str__(self):
        return f"Order #{self.id} - {self.product.title}"

class ProductReview(models.Model):
    product = models.ForeignKey(Products, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)], default=5) 
    comment = models.TextField(max_length=500, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.user.username} - {self.product.title} - {self.rating}"

class Payment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="payments")
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    timestamp = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20, 
        choices=(('Pending', 'Pending'), ('Completed', 'Completed'), ('Failed', 'Failed'))
    )

    def __str__(self):
        return f"Payment {self.id} - {self.status}"