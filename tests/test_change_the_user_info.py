import allure
from api.api_user import UserAPI
from data.users_data import UserData

@allure.suite("Изменение данных пользователя")
class TestChangeUserData:

    @allure.title("Изменение email авторизованного пользователя")
    def test_change_email_auth_user(self, create_user):
        token = create_user[3]
        payload = {"email": UserData.create_random_user()["email"]}
        response = UserAPI.update(payload, token)
        assert response.status_code == 200
        assert response.json()["user"]["email"] == payload["email"]

    @allure.title("Изменение password авторизованного пользователя")
    def test_change_password_auth_user(self, create_user):
        token = create_user[3]
        payload = {"password": UserData.create_random_user()["password"]}
        response = UserAPI.update(payload, token)
        assert response.status_code == 200
        assert response.json().get("success") is True

    @allure.title("Изменение имени авторизованного пользователя")
    def test_change_name_auth_user(self, create_user):
        token = create_user[3]
        payload = {"name": UserData.create_random_user()["name"]}
        response = UserAPI.update(payload, token)
        assert response.status_code == 200
        assert response.json()["user"]["name"] == payload["name"]

    @allure.title("Изменение данных пользователя без авторизации")
    def test_change_user_data_not_auth(self):
        payload = UserData.create_random_user()
        response = UserAPI.update(payload)
        assert response.status_code == 401
        assert response.json()["message"] == "You should be authorised"
