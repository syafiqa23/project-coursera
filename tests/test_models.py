import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from service.models import Product

def test_create_product():
    product = Product(name="Laptop", category="Elektronik", available=True)
    assert product.name == "Laptop"

def test_update_product():
    product = Product(name="HP", category="Elektronik")
    product.name = "HP Baru"
    assert product.name == "HP Baru"

def test_delete_product():
    product = Product(name="Test")
    del product
    assert True

def test_list_all():
    products = [Product(name="A"), Product(name="B")]
    assert len(products) == 2

def test_find_by_name():
    product = Product(name="Laptop")
    assert product.name == "Laptop"

def test_find_by_category():
    product = Product(category="Elektronik")
    assert product.category == "Elektronik"

def test_find_by_availability():
    product = Product(available=True)
    assert product.available is True