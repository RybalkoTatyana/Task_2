import allure
from api.api_order import OrderAPI
from data.ingredient import Ingredient

@allure.suite("Показ заказов пользователя")
class TestGetOrderUser:

    @allure.title("Получение заказов авторизованного пользователя")
    def test_get_orders_auth_user(self, create_user):
        token = create_user[3]
        OrderAPI.create_order(Ingredient.correct_ingredients_data, token=token)
        response = OrderAPI.get_orders(token)
        assert response.status_code == 200
        assert len(response.json()["orders"]) > 0

    @allure.title("Получение заказов неавторизованного пользователя")
    def test_get_orders_not_auth_user(self):
        response = OrderAPI.get_orders()
        assert response.status_code == 401
        assert response.json()["message"] == "You should be authorised"
