import allure
import requests

from data import Endpoints


# Запросы по пользователю
class UserApi:

    @staticmethod
    @allure.step("Отправляем запрос на регистрацию пользователя")
    def register(payload):
        return requests.post(Endpoints.REGISTER, json=payload)

    @staticmethod
    @allure.step("Отправляем запрос на логин пользователя")
    def login(payload):
        return requests.post(Endpoints.LOGIN, json=payload)

    @staticmethod
    @allure.step("Удаляем пользователя")
    def delete(access_token):
        return requests.delete(Endpoints.USER, headers={"Authorization": access_token})
