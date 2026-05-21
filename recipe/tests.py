from django.test import TestCase
from .models import Category, Recipe

class RecipeAppTests(TestCase):
    def test_category_creation(self):
        category = Category.objects.create(name="Desserts")
        self.assertEqual(category.name, "Desserts")

    def test_category_iter(self):
        category = Category.objects.create(name="Soups")
        category_dict = dict(category)
        self.assertEqual(category_dict['name'], "Soups")

    def test_recipe_creation(self):
        category = Category.objects.create(name="Main")
        recipe = Recipe.objects.create(
            title="Borscht",
            description="Traditional soup",
            instructions="Boil everything",
            ingredients="Beets, meat, potatoes",
            category=category
        )
        self.assertEqual(recipe.title, "Borscht")
        self.assertEqual(recipe.category.name, "Main")