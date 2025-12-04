import allure
import pytest
from api.api_user import UserAPI
from data.users_data import UserData

@allure.suite("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание нового пользователя")
    def test_create_random_user_positive(self):
        new_user = UserData.create_random_user()
        response = UserAPI.create(new_user)
        assert response.status_code == 200
        assert response.json().get("success") is True
        UserAPI.delete(new_user)

    @allure.title("Создание существующего пользователя")
    def test_create_existing_user_error(self):
        response = UserAPI.create(UserData.data_full)
        response = UserAPI.create(UserData.data_full)
        assert response.status_code == 403
        assert 'User already exists' in response.text
        UserAPI.delete(UserData.data_full)

    @allure.title("Создание пользователя с некорректными данными")
    @pytest.mark.parametrize("user_data", [
        UserData.data_not_email,
        UserData.data_not_password,
        UserData.data_not_name
    ])
    def test_create_user_with_invalid_data(self, user_data):
        response = UserAPI.create(user_data)
        assert response.status_code == 403
        assert "Email, password and name are required fields" in response.text
