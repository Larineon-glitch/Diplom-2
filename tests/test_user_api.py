import pytest
import requests
from conftest import BASE_URL


class TestUserAPI:
    
    def test_create_unique_user(self, base_url, user_data):
        "Создание уникального пользователя"
        user = user_data()
        response = requests.post(f"{base_url}/api/auth/register", json=user)
        
        assert response.status_code == 200
        data = response.json()
        assert data.get("success") == True
        assert data.get("user").get("email") == user["email"]
        assert data.get("user").get("name") == user["name"]
        assert data.get("accessToken") is not None
    
    def test_create_existing_user(self, base_url, existing_user):
        "Создание пользователя, который уже зарегистрирован"
        response = requests.post(f"{base_url}/api/auth/register", json=existing_user)
        
        assert response.status_code == 403
        data = response.json()
        assert data.get("success") == False
        assert "User already exists" in data.get("message", "")
    
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_field(self, base_url, missing_field, user_data):
        "Создание пользователя с пропущенным полем"
        user = user_data()
        del user[missing_field]
        
        response = requests.post(f"{base_url}/api/auth/register", json=user)
        
        assert response.status_code == 403
        data = response.json()
        assert data.get("success") == False
        assert "Email, password and name are required fields" in data.get("message", "")
    
    def test_login_existing_user(self, base_url, existing_user):
        "Вход под существующим пользователем"
        response = requests.post(f"{base_url}/api/auth/login", json={
            "email": existing_user["email"],
            "password": existing_user["password"]
        })
        
        assert response.status_code == 200
        data = response.json()
        assert data.get("success") == True
        assert data.get("user").get("email") == existing_user["email"]
        assert data.get("accessToken") is not None
    
    def test_login_with_invalid_credentials(self, base_url, existing_user):
        "Вход с неверным логином и паролем"
        # Неверный пароль
        response = requests.post(f"{base_url}/api/auth/login", json={
            "email": existing_user["email"],
            "password": "wrong_password"
        })
        
        assert response.status_code == 401
        data = response.json()
        assert data.get("success") == False
        assert "email or password are incorrect" in data.get("message", "").lower()
        
        # Неверный email
        response = requests.post(f"{base_url}/api/auth/login", json={
            "email": "wrong@example.com",
            "password": existing_user["password"]
        })
        
        assert response.status_code == 401
        data = response.json()
        assert data.get("success") == False