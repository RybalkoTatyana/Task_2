import pytest
import requests

from data.handle import Urls, Handle
from data.users_data import UserData


@pytest.fixture(scope="function")
def create_user():
    payload = UserData.create_random_user()
    login_data = payload.copy()
    del login_data["name"]
    
    response = requests.post(f"{Urls.MAIN_URL}{Handle.CREATE_USER}", data=payload)
    if response.status_code != 200 or not response.json().get("success"):
        pytest.skip(f"Не удалось создать пользователя: {response.json()}")
    
    try:
        token = response.json()["accessToken"]
    except KeyError:
        pytest.skip("В ответе отсутствует accessToken")
    
    yield response, payload, login_data, token
    requests.delete(f"{Urls.MAIN_URL}{Handle.DELETE_USER}", headers={'Authorization': f'{token}'})