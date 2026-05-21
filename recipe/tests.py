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