from django.db import models
# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=50)

    def __str__(self):
        return self.name
    
class MenuItem(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField()
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    price=models.DecimalField(max_digits=9,decimal_places=3)
    is_veg=models.BooleanField(default=False)

    def __str__(self):
        return self.name