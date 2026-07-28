# helpers.py
import requests
import random
import string
from data import BASE_URL


def generate_user_data():
    """Генерирует уникальные данные для нового пользователя."""
    email = f"test_{''.join(random.choices(string.ascii_lowercase + string.digits, k=8))}@example.com"
    password = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    name = f"User_{''.join(random.choices(string.ascii_letters, k=6))}"
    return {"email": email, "password": password, "name": name}


def create_user(user_data):
    """Отправляет запрос на регистрацию нового пользователя."""
    return requests.post(f"{BASE_URL}/api/auth/register", json=user_data)


def delete_user(access_token):
    """Удаляет пользователя по токену авторизации."""
    if access_token:
        headers = {"Authorization": access_token}
        # ИСПРАВЛЕНО: правильный метод для удаления - DELETE
        requests.delete(f"{BASE_URL}/api/auth/user", headers=headers)


def login_user(login_data):
    """Отправляет запрос на логин пользователя."""
    return requests.post(f"{BASE_URL}/api/auth/login", json=login_data)


def get_ingredients():
    """Получает список доступных ингредиентов."""
    return requests.get(f"{BASE_URL}/api/ingredients")


def get_user_token(email, password):
    """Получает токен авторизации для пользователя."""
    response = login_user({"email": email, "password": password})
    if response.status_code == 200:
        return response.json().get("accessToken")
    return None