import requests
from data.handle import Urls, Handle

class OrderAPI:

    @staticmethod
    def create_order(order_data, token=None):
        headers = {"Authorization": token} if token else {}
        return requests.post(f"{Urls.MAIN_URL}{Handle.MAKE_ORDER}", json=order_data, headers=headers)

    @staticmethod
    def get_orders(token=None):
        headers = {"Authorization": token} if token else {}
        return requests.get(f"{Urls.MAIN_URL}{Handle.GET_ORDERS}", headers=headers)
