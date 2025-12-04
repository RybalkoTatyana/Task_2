from faker import Faker

fake = Faker()

class UserData:
    # Фиксированные данные для логина или проверки существующего пользователя
    data_correct = {"email": "tatyana@mail.ru", "password": "qwe123"}
    data_negative = {"email": "nevalid@mail.ru", "password": "qwe123"}

    data_full = {"email": "tatyana@mail.ru", "password": "qwe123", "name": "Username"}
    data_not_email = {"email": "", "password": "qwe123", "name": "Username"}
    data_not_password = {"email": "tatyana@mail.ru", "password": "", "name": "Username"}
    data_not_name = {"email": "tatyana@mail.ru", "password": "qwe123", "name": ""}
    data_upd = {"email": "tatyana@mail.ru", "password": "qwe123", "name": "otherName"}

    @staticmethod
    def create_random_user():
        """Генерирует случайного пользователя для тестов"""
        return {
            "email": f"test_{fake.random_number(6)}@mail.ru",
            "password": fake.password(),
            "name": fake.name()
        }
