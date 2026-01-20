from django.views import View
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User

from .models import Recipe, MealType

class HomeView(View):
    def get(self, request, meal_type_id=None):
        recipes = Recipe.objects.all()
        meal_types = MealType.objects.all()

        if meal_type_id:
            recipes = recipes.filter(meal_type_id=meal_type_id)

        return render(request, "home.html", {
            "recipes": recipes,
            "meal_types": meal_types
        })

class AddRecipeView(LoginRequiredMixin, View):
    def get(self, request):
        meal_types = MealType.objects.all()
        return render(request, "add_recipe.html", {
            "meal_types": meal_types
        })

    def post(self, request):
        Recipe.objects.create(
            title=request.POST["title"],
            description=request.POST["description"],
            ingredients=request.POST["ingredients"],
            steps=request.POST["steps"],
            image=request.FILES.get("image"),
            created_by=request.user,
            meal_type_id=request.POST.get("meal_type") or None
        )
        return redirect("home")

class ViewRecipe(View):
    def get(self, request, id):
        recipe = Recipe.objects.get(id=id)
        return render(request, "view_recipe.html", {
            "recipe": recipe
        })

class RegisterView(View):
    def get(self, request):
        return render(request, "register.html")

    def post(self, request):
        username = request.POST["username"]
        password = request.POST["password"]

        if User.objects.filter(username=username).exists():
            return render(request, "register.html", {
                "error": "Username already exists"
            })

        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect("home")

class LoginView(View):
    def get(self, request):
        return render(request, "login.html")

    def post(self, request):
        user = authenticate(
            request,
            username=request.POST["username"],
            password=request.POST["password"]
        )

        if user:
            login(request, user)
            return redirect("home")

        return render(request, "login.html", {
            "error": "Invalid credentials"
        })

class LogoutView(View):
    def get(self, request):
        logout(request)
        return redirect("home")
