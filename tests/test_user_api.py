import pytest
import requests
import allure
from data import BASE_URL 


@allure.epic("API Тесты")
@allure.feature("Пользователь")
class TestUserAPI:
    
    @allure.story("Создание пользователя")
    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, user_data):
        "Создание уникального пользователя"
        user = user_data()
        
        with allure.step(f"Регистрация пользователя {user['email']}"):
            response = requests.post(f"{BASE_URL}/api/auth/register", json=user)
            access_token = response.json().get("accessToken") if response.status_code == 200 else None
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 200
            data = response.json()
            assert data.get("success") == True
            assert data.get("user").get("email") == user["email"]
            assert data.get("user").get("name") == user["name"]
            assert data.get("accessToken") is not None
        
        if access_token:
            with allure.step("Удаление пользователя"):
                headers = {"Authorization": access_token}
                requests.delete(f"{BASE_URL}/api/auth/user", headers=headers)
    
    @allure.story("Создание пользователя")
    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user(self, existing_user):
        "Создание пользователя, который уже зарегистрирован"
        with allure.step(f"Попытка регистрации существующего пользователя {existing_user['email']}"):
            response = requests.post(f"{BASE_URL}/api/auth/register", json=existing_user)
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 403
            data = response.json()
            assert data.get("success") == False
            assert "User already exists" in data.get("message", "")
    
    @allure.story("Создание пользователя")
    @allure.title("Создание пользователя без обязательного поля")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_field(self, missing_field, user_data):
        "Создание пользователя с пропущенным полем"
        user = user_data()
        del user[missing_field]
        
        with allure.step(f"Регистрация без поля '{missing_field}'"):
            response = requests.post(f"{BASE_URL}/api/auth/register", json=user)
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 403
            data = response.json()
            assert data.get("success") == False
            assert "Email, password and name are required fields" in data.get("message", "")
    
    @allure.story("Логин пользователя")
    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user(self, existing_user):
        "Вход под существующим пользователем"
        with allure.step(f"Логин пользователя {existing_user['email']}"):
            response = requests.post(f"{BASE_URL}/api/auth/login", json={
                "email": existing_user["email"],
                "password": existing_user["password"]
            })
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 200
            data = response.json()
            assert data.get("success") == True
            assert data.get("user").get("email") == existing_user["email"]
            assert data.get("accessToken") is not None
    
    @allure.story("Логин пользователя")
    @allure.title("Вход с неверным логином и паролем")
    def test_login_with_invalid_credentials(self, existing_user):
        "Вход с неверным логином и паролем"
        with allure.step("Попытка входа с неверным паролем"):
            response = requests.post(f"{BASE_URL}/api/auth/login", json={
                "email": existing_user["email"],
                "password": "wrong_password"
            })
            assert response.status_code == 401
            data = response.json()
            assert data.get("success") == False
            assert "email or password are incorrect" in data.get("message", "").lower()
        
        with allure.step("Попытка входа с неверным email"):
            response = requests.post(f"{BASE_URL}/api/auth/login", json={
                "email": "wrong@example.com",
                "password": existing_user["password"]
            })
            assert response.status_code == 401
            data = response.json()
            assert data.get("success") == False