import pytest
import requests
import random
import string
from data import BASE_URL

@pytest.fixture
def base_url():
    return BASE_URL


@pytest.fixture
def user_data():
    "Генерация уникальных данных пользователя"
    def _generate():
        email = f"test_{''.join(random.choices(string.ascii_lowercase + string.digits, k=8))}@example.com"
        password = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
        name = f"User_{''.join(random.choices(string.ascii_letters, k=6))}"
        return {"email": email, "password": password, "name": name}
    return _generate


@pytest.fixture
def existing_user():
    "Создание существующего пользователя для тестов"
    user = {
        "email": "test_user_123@example.com",
        "password": "password123",
        "name": "TestUser"
    }
    response = requests.post(f"{BASE_URL}/api/auth/register", json=user)
    access_token = response.json().get("accessToken") if response.status_code == 200 else None
    
    yield user
    
    # Удаляем пользователя после теста
    if access_token:
        headers = {"Authorization": access_token}
        requests.delete(f"{BASE_URL}/api/auth/user", headers=headers)


@pytest.fixture
def auth_token(existing_user):
    "Получение токена авторизации"
    response = requests.post(f"{BASE_URL}/api/auth/login", json={
        "email": existing_user["email"],
        "password": existing_user["password"]
    })
    data = response.json()
    return data.get("accessToken")


@pytest.fixture
def ingredient_data():
    "Получение списка ингредиентов"
    response = requests.get(f"{BASE_URL}/api/ingredients")
    data = response.json()
    if data.get("success"):
        ingredients = data.get("data", [])
        if ingredients:
            return [{"_id": ingredients[0]["_id"]}]
    return None