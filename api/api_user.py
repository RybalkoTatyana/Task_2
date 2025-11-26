import requests
from data.handle import Urls, Handle

class UserAPI:

    @staticmethod
    def create(user_data):
        return requests.post(f"{Urls.MAIN_URL}{Handle.CREATE_USER}", json=user_data)

    @staticmethod
    def login(user_data):
        return requests.post(f"{Urls.MAIN_URL}{Handle.LOGIN}", json=user_data)

    @staticmethod
    def update(user_data, token=None):
        headers = {"Authorization": token} if token else {}
        return requests.patch(f"{Urls.MAIN_URL}{Handle.CHANGE_USER_DATA}", json=user_data, headers=headers)

    @staticmethod
    def delete(user_data):
        return requests.delete(f"{Urls.MAIN_URL}{Handle.DELETE_USER}", json=user_data)
