import pytest
import requests
import allure
from data import BASE_URL


@allure.epic("API Тесты")
@allure.feature("Заказы")
class TestOrderAPI:
    
    @allure.story("Создание заказа")
    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_auth(self, auth_token, ingredient_data):
        "Создание заказа с авторизацией"
        if not ingredient_data:
            pytest.skip("No ingredients available")
        
        headers = {"Authorization": auth_token}
        
        with allure.step("Отправка запроса на создание заказа"):
            response = requests.post(
                f"{BASE_URL}/api/orders",
                json={"ingredients": ingredient_data},
                headers=headers
            )
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 200
            data = response.json()
            assert data.get("success") == True
            assert data.get("order") is not None
            assert data.get("order").get("number") is not None
    
    @allure.story("Создание заказа")
    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self, ingredient_data):
        "Создание заказа без авторизации"
        if not ingredient_data:
            pytest.skip("No ingredients available")
        
        with allure.step("Отправка запроса на создание заказа без авторизации"):
            response = requests.post(
                f"{BASE_URL}/api/orders",
                json={"ingredients": ingredient_data}
            )
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 200
            data = response.json()
            assert data.get("success") == True
            assert data.get("order") is not None
    
    @allure.story("Создание заказа")
    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients(self, auth_token, ingredient_data):
        "Создание заказа с ингредиентами"
        if not ingredient_data:
            pytest.skip("No ingredients available")
        
        headers = {"Authorization": auth_token}
        
        with allure.step("Отправка запроса на создание заказа с ингредиентами"):
            response = requests.post(
                f"{BASE_URL}/api/orders",
                json={"ingredients": ingredient_data},
                headers=headers
            )
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 200
            data = response.json()
            assert data.get("success") == True
            assert len(data.get("order").get("ingredients")) > 0
    
    @allure.story("Создание заказа")
    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, auth_token):
        "Создание заказа без ингредиентов"
        headers = {"Authorization": auth_token}
        
        with allure.step("Отправка запроса на создание заказа без ингредиентов"):
            response = requests.post(
                f"{BASE_URL}/api/orders",
                json={"ingredients": []},
                headers=headers
            )
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 400
            data = response.json()
            assert data.get("success") == False
            assert "Ingredient ids must be provided" in data.get("message", "")
    
    @allure.story("Создание заказа")
    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_with_invalid_hash(self, auth_token):
        "Создание заказа с неверным хешем ингредиента"
        headers = {"Authorization": auth_token}
        
        with allure.step("Отправка запроса на создание заказа с неверным хешем"):
            response = requests.post(
                f"{BASE_URL}/api/orders",
                json={"ingredients": [{"_id": "invalid_hash_123"}]},
                headers=headers
            )
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 500