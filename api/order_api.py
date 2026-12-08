import allure
import requests

from data import Endpoints


# Запросы по заказам и ингредиентам
class OrderApi:

    @staticmethod
    @allure.step("Получаем список ингредиентов")
    def get_ingredients():
        return requests.get(Endpoints.INGREDIENTS)

    @staticmethod
    @allure.step("Создаём заказ с ингредиентами {ingredients}")
    def create(ingredients, access_token=None):
        headers = {"Authorization": access_token} if access_token else {}
        return requests.post(Endpoints.ORDERS, json={"ingredients": ingredients}, headers=headers)
