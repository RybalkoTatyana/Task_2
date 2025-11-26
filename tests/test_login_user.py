import allure
from api.api_user import UserAPI
from data.users_data import UserData

@allure.suite("Авторизация")
class TestLogin:

    @allure.title("Авторизация существующего пользователя")
    def test_login_correct_user(self):
        response = UserAPI.login(UserData.data_correct)
        assert response.status_code == 200
        assert response.json().get("success") is True

    @allure.title("Авторизация несуществующего пользователя")
    def test_login_invalid_user(self):
        response = UserAPI.login(UserData.data_negative)
        assert response.status_code == 401
        assert response.json().get("success") is False
