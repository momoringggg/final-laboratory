from django.urls import path
from .views import (
    HomeView, AddRecipeView, ViewRecipe,
    RegisterView, LoginView, LogoutView
)

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("meal/<int:meal_type_id>/", HomeView.as_view(), name="meal_type"),
    path("add/", AddRecipeView.as_view(), name="add_recipe"),
    path("recipe/<int:id>/", ViewRecipe.as_view(), name="view_recipe"),
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
]
