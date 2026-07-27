import pytest
import requests
from conftest import BASE_URL


class TestOrderAPI:
    
    def test_create_order_with_auth(self, base_url, auth_token, ingredient_data):
        "Создание заказа с авторизацией"
        if not ingredient_data:
            pytest.skip("No ingredients available")
        
        headers = {"Authorization": auth_token}
        response = requests.post(
            f"{base_url}/api/orders",
            json={"ingredients": ingredient_data},
            headers=headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data.get("success") == True
        assert data.get("order") is not None
        assert data.get("order").get("number") is not None
    
    def test_create_order_without_auth(self, base_url, ingredient_data):
        "Создание заказа без авторизации"
        if not ingredient_data:
            pytest.skip("No ingredients available")
        
        response = requests.post(
            f"{base_url}/api/orders",
            json={"ingredients": ingredient_data}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data.get("success") == True
        assert data.get("order") is not None
    
    def test_create_order_with_ingredients(self, base_url, auth_token, ingredient_data):
        "Создание заказа с ингредиентами"
        if not ingredient_data:
            pytest.skip("No ingredients available")
        
        headers = {"Authorization": auth_token}
        response = requests.post(
            f"{base_url}/api/orders",
            json={"ingredients": ingredient_data},
            headers=headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data.get("success") == True
        assert len(data.get("order").get("ingredients")) > 0
    
    def test_create_order_without_ingredients(self, base_url, auth_token):
        "Создание заказа без ингредиентов"
        headers = {"Authorization": auth_token}
        response = requests.post(
            f"{base_url}/api/orders",
            json={"ingredients": []},
            headers=headers
        )
        
        assert response.status_code == 400
        data = response.json()
        assert data.get("success") == False
        assert "Ingredient ids must be provided" in data.get("message", "")
    
    def test_create_order_with_invalid_hash(self, base_url, auth_token):
        "Создание заказа с неверным хешем ингредиента"
        headers = {"Authorization": auth_token}
        response = requests.post(
            f"{base_url}/api/orders",
            json={"ingredients": [{"_id": "invalid_hash_123"}]},
            headers=headers
        )
        
        assert response.status_code == 500