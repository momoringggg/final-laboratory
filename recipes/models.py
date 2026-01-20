from django.db import models
from django.contrib.auth.models import User

class MealType(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Recipe(models.Model):
    title = models.CharField(max_length=200)
    description = models.CharField(max_length=255, blank=True)
    ingredients = models.TextField()
    steps = models.TextField()
    image = models.ImageField(upload_to='recipes/', blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    meal_type = models.ForeignKey(MealType,on_delete=models.SET_NULL,null=True,blank=True)

    def __str__(self):
        return self.title
