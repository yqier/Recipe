from django import forms
from .models import Recipe, Ingredient, Category


class RecipeForm(forms.ModelForm):
    ingredients = forms.ModelMultipleChoiceField(
        queryset=Ingredient.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    other_category = forms.CharField(
        required=False,
        widget=forms.TextInput(
            attrs={
                'placeholder': 'Russian Traditional Food'
            }
        )
    )

    other_ingredients = forms.CharField(
        required=False,
        widget=forms.TextInput(
            attrs={
                'placeholder': 'Garlic, Ginger, Sichuan Pepper'
            }
        )
    )

    calories = forms.IntegerField(
        widget=forms.NumberInput(
            attrs={
                'placeholder': '350'
            }
        )
    )

    protein = forms.FloatField(
        widget=forms.NumberInput(
            attrs={
                'placeholder': '25'
            }
        )
    )

    fat = forms.FloatField(
        widget=forms.NumberInput(
            attrs={
                'placeholder': '12'
            }
        )
    )

    carbohydrates = forms.FloatField(
        widget=forms.NumberInput(
            attrs={
                'placeholder': '40'
            }
        )
    )

    class Meta:
        model = Recipe
        fields = [
            'title',
            'description',
            'cooking_time',
            'difficulty',
            'is_vegetarian',
            'image',
            'category',
            'ingredients',
        ]

    def clean(self):
        cleaned_data = super().clean()
        category = cleaned_data.get('category')
        other_category = self.data.get('other_category')
        ingredients = cleaned_data.get('ingredients')
        other_ingredients = self.data.get('other_ingredients')

        # Category检查
        if not category and not str(other_category).strip():
            self.add_error('category', 'Please select a category.')
            self.add_error('other_category', 'Or enter a new category.')

        # Ingredient检查
        if not ingredients and not str(other_ingredients).strip():
            self.add_error('ingredients', 'Please select ingredients.')
            self.add_error('other_ingredients', 'Or enter new ingredients.')

        return cleaned_data

    def clean_cooking_time(self):
        cooking_time = self.cleaned_data['cooking_time']
        if cooking_time <= 0:
            raise forms.ValidationError("Cooking time must be greater than 0.")
        return cooking_time

    def clean_calories(self):
        calories = self.cleaned_data['calories']
        if calories < 0:
            raise forms.ValidationError("Calories cannot be negative.")
        return calories

    def clean_protein(self):
        protein = self.cleaned_data['protein']
        if protein < 0:
            raise forms.ValidationError("Protein cannot be negative.")
        return protein

    def clean_fat(self):
        fat = self.cleaned_data['fat']
        if fat < 0:
            raise forms.ValidationError("Fat cannot be negative.")
        return fat

    def clean_carbohydrates(self):
        carbohydrates = self.cleaned_data['carbohydrates']
        if carbohydrates < 0:
            raise forms.ValidationError("Carbohydrates cannot be negative.")
        return carbohydrates

    def clean_other_category(self):
        category = self.cleaned_data.get('other_category')
        if category:
            category = category.strip()
            if len(category) < 2:
                raise forms.ValidationError("Category name is too short.")
            if category.isdigit():
                raise forms.ValidationError("Category cannot contain only numbers.")
            
            existing = Category.objects.filter(name__iexact=category).first()

            if existing:
                raise forms.ValidationError(
                    f'Category "{existing.name}" already exists. Please select it from the list.'
                )
        return category

    def clean_other_ingredients(self):
        ingredients = self.cleaned_data.get('other_ingredients')
        if ingredients:
            names = ingredients.replace('，', ',').split(',')
            valid_names = []
            for name in names:
                name = name.strip()
                if name:
                    valid_names.append(name)

            if len(valid_names) == 0:
                raise forms.ValidationError("Please enter valid ingredient names.")

            for name in valid_names:
                if len(name) < 2:
                    raise forms.ValidationError(f'"{name}" is too short.')
                if name.isdigit():
                    raise forms.ValidationError(f'"{name}" cannot be only numbers.')
                
                existing = Ingredient.objects.filter(name__iexact=name).first()

                if existing:
                    raise forms.ValidationError(
                        f'Ingredient "{existing.name}" already exists. Please select it from the list.'
                    )

        return ingredients