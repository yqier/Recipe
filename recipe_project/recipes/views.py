from django.shortcuts import render, get_object_or_404, redirect

from .models import (
    Recipe,
    NutritionInfo,
    Category,
    Ingredient
)

from .forms import RecipeForm


def home(request):
    recipes = Recipe.objects.order_by('-created_at')[:6]
    return render(request, 'recipes/home.html', {
        'recipes': recipes
    })


def recipe_list(request):
    recipes = Recipe.objects.all()
    return render(request, 'recipes/recipe_list.html', {
        'recipes': recipes
    })


def recipe_detail(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)

    hours = recipe.cooking_time // 60
    minutes = recipe.cooking_time % 60

    return render(
        request,
        'recipes/recipe_detail.html',
        {
            'recipe': recipe,
            'hours': hours,
            'minutes': minutes,
        }
    )


def add_recipe(request):
    if request.method == "POST":
        form = RecipeForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            recipe = form.save(commit=False)

            other_category = form.cleaned_data['other_category']

            if other_category:
                category, created = Category.objects.get_or_create(name=other_category.strip())
                recipe.category = category
            else:
                recipe.category = form.cleaned_data['category']

            recipe.save()
            form.save_m2m()

            other_ingredients = form.cleaned_data['other_ingredients']
            if other_ingredients:
                other_ingredients = other_ingredients.replace('，', ',')
                ingredient_names = other_ingredients.split(',')
                for name in ingredient_names:
                    name = name.strip()
                    if name:
                        ingredient, created = Ingredient.objects.get_or_create(name=name)
                        recipe.ingredients.add(ingredient)

            NutritionInfo.objects.create(
                recipe=recipe,
                calories=form.cleaned_data['calories'],
                protein=form.cleaned_data['protein'],
                fat=form.cleaned_data['fat'],
                carbohydrates=form.cleaned_data['carbohydrates'],
            )

            return redirect('recipe_list')

    else:
        form = RecipeForm()

    return render(
        request,
        'recipes/add_recipe.html',
        {
            'form': form
        }
    )


def edit_recipe(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)

    if request.method == 'POST':
        form = RecipeForm(
            request.POST,
            request.FILES,
            instance=recipe
        )

        if form.is_valid():
            recipe = form.save(commit=False)

            other_category = form.cleaned_data.get('other_category')
            if other_category:
                category, created = Category.objects.get_or_create(name=other_category.strip())
                recipe.category = category
            else:
                recipe.category = form.cleaned_data['category']

            recipe.save()
            recipe.ingredients.set(form.cleaned_data['ingredients'])

            other_ingredients = form.cleaned_data.get('other_ingredients')
            if other_ingredients:
                other_ingredients = other_ingredients.replace('，', ',')
                names = other_ingredients.split(',')
                for name in names:
                    name = name.strip()
                    if name:
                        ingredient, created = Ingredient.objects.get_or_create(name=name)
                        recipe.ingredients.add(ingredient)

            nutrition, created = NutritionInfo.objects.get_or_create(recipe=recipe)
            nutrition.calories = form.cleaned_data['calories']
            nutrition.protein = form.cleaned_data['protein']
            nutrition.fat = form.cleaned_data['fat']
            nutrition.carbohydrates = form.cleaned_data['carbohydrates']
            nutrition.save()

            return redirect('recipe_detail', pk=recipe.pk)

    else:
        nutrition = recipe.nutritioninfo
        form = RecipeForm(
            instance=recipe,
            initial={
                'calories': nutrition.calories,
                'protein': nutrition.protein,
                'fat': nutrition.fat,
                'carbohydrates': nutrition.carbohydrates,
            }
        )

    return render(
        request,
        'recipes/edit_recipe.html',
        {
            'form': form,
            'recipe': recipe,
        }
    )


def delete_recipe(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)

    if request.method == 'POST':
        recipe.delete()
        return redirect('recipe_list')

    return render(
        request,
        'recipes/delete_recipe.html',
        {
            'recipe': recipe
        }
    )