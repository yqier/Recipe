from django.db import models


class Category(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    description = models.TextField(
        blank=True
    )

    def __str__(self):
        return self.name


class Ingredient(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):
        return self.name


class Recipe(models.Model):

    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    ]

    title = models.CharField(max_length=200)

    description = models.TextField()

    cooking_time = models.IntegerField()

    created_at = models.DateField(auto_now_add=True)

    difficulty = models.CharField(
        max_length=10,
        choices=DIFFICULTY_CHOICES
    )

    is_vegetarian = models.BooleanField(
    default=False
)

    image = models.ImageField(upload_to='recipes/')

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='recipes',
        null=True,
        blank=True
    ) 

    ingredients = models.ManyToManyField(
        Ingredient,
        related_name='recipes'
    )

    def __str__(self):
        return self.title


class NutritionInfo(models.Model):

    recipe = models.OneToOneField(
        Recipe,
        on_delete=models.CASCADE
    )

    calories = models.IntegerField()

    protein = models.FloatField()

    fat = models.FloatField()

    carbohydrates = models.FloatField()

    note = models.TextField(
        blank=True,
        default="Values are approximate and may vary depending on ingredients and cooking methods."
    )

    def __str__(self):
        return f"Nutrition for {self.recipe.title}"