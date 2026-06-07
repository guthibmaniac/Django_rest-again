from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField('category name', max_length=50)

    def __str__(self):
        return self.name


class Car(models.Model):
    name = models.CharField('car name', max_length=50)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='car_category')
    price = models.PositiveIntegerField('car price')

    def __str__(self):
        return self.name    
    