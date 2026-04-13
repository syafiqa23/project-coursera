import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import pytest
from service.routes import app, products



# =========================
# FIXTURE CLIENT
# =========================
@pytest.fixture
def client():
    app.config["TESTING"] = True
    return app.test_client()


# =========================
# SETUP DATA (RESET DATA TIAP TEST)
# =========================
@pytest.fixture(autouse=True)
def setup_data():
    products.clear()
    products.extend([
        {"id": 0, "name": "Laptop", "category": "Elektronik", "available": True},
        {"id": 1, "name": "HP", "category": "Elektronik", "available": False},
        {"id": 2, "name": "Sepatu", "category": "Fashion", "available": True}
    ])


# =========================
# TEST: READ PRODUCT
# =========================
def test_read_product(client):
    res = client.get("/products/1")
    assert res.status_code == 200
    data = res.get_json()
    assert data["name"] == "HP"


# =========================
# TEST: UPDATE PRODUCT
# =========================
def test_update_product(client):
    res = client.put("/products/1", json={
        "name": "HP Baru",
        "category": "Elektronik",
        "available": True
    })
    assert res.status_code == 200
    data = res.get_json()
    assert data["name"] == "HP Baru"


# =========================
# TEST: DELETE PRODUCT
# =========================
def test_delete_product(client):
    res = client.delete("/products/1")
    assert res.status_code == 204

    # pastikan sudah terhapus
    res = client.get("/products/1")
    assert res.status_code == 404


# =========================
# TEST: LIST ALL PRODUCTS
# =========================
def test_list_all_products(client):
    res = client.get("/products")
    assert res.status_code == 200
    data = res.get_json()
    assert len(data) == 3


# =========================
# TEST: FILTER BY NAME
# =========================
def test_list_by_name(client):
    res = client.get("/products?name=Laptop")
    assert res.status_code == 200
    data = res.get_json()
    assert len(data) == 1
    assert data[0]["name"] == "Laptop"


# =========================
# TEST: FILTER BY CATEGORY
# =========================
def test_list_by_category(client):
    res = client.get("/products?category=Elektronik")
    assert res.status_code == 200
    data = res.get_json()
    assert len(data) == 2


# =========================
# TEST: FILTER BY AVAILABILITY
# =========================
def test_list_by_availability(client):
    res = client.get("/products?available=true")
    assert res.status_code == 200
    data = res.get_json()
    assert len(data) == 2