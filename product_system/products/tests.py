from django.test import TestCase
from .models import Product

class ProductModelTest(TestCase):

    def setUp(self):
        self.product = Product.objects.create(name="Test Product", price=9.99)

    def test_product_creation(self):
        self.assertEqual(self.product.name, "Test Product")
        self.assertEqual(self.product.price, 9.99)

    def test_product_string_representation(self):
        self.assertEqual(str(self.product), "Test Product")

    def test_product_info(self):
        self.assertEqual(self.product.product_info(), "Test Product - $9.99")