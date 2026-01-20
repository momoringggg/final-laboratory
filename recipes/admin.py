from django.contrib import admin
from .models import Recipe, MealType


admin.site.register(MealType)


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ('title', 'meal_type', 'created_by')
    list_filter = ('meal_type',)
