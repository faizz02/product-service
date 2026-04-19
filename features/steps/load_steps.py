from behave import given
from service.models import Product

@given('a product exists')
def step_impl(context):
    product = Product(name="Test", category="Food", available=True)
    product.create()