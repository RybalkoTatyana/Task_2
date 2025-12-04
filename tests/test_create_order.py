import allure
from api.api_order import OrderAPI
from data.ingredient import Ingredient

@allure.suite("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа авторизованным пользователем")
    def test_create_auth_order(self, create_user):
        token = create_user[3]
        response = OrderAPI.create_order(Ingredient.correct_ingredients_data, token=token)
        assert response.status_code == 200
        assert response.json().get("success") is True

    @allure.title("Создание заказа неавторизованным пользователем")
    def test_create_not_auth_order(self):
        response = OrderAPI.create_order(Ingredient.correct_ingredients_data)
        assert response.status_code == 200
        assert response.json().get("success") is True

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self):
        response = OrderAPI.create_order([])
        assert response.status_code == 400
        assert response.json()["message"] == "Ingredient ids must be provided"

    @allure.title("Создание заказа с некорректным ингредиентом")
    def test_create_order_invalid_ingredient(self):
        response = OrderAPI.create_order(Ingredient.incorrect_ingredients_data)
        assert response.status_code == 500
        assert "Internal Server Error" in response.text
