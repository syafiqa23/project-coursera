from behave import given
from service.routes import products

@given('database has products')
def step_impl(context):
    products.clear()
    products.extend([
        {"id": 0, "name": "Laptop", "category": "Elektronik", "available": True},
        {"id": 1, "name": "HP", "category": "Elektronik", "available": False},
        {"id": 2, "name": "Sepatu", "category": "Fashion", "available": True}
    ])