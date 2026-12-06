import allure
import pytest

from api.user_api import UserApi
from data import Messages
from helpers import random_string


@allure.feature("Логин пользователя")
class TestLogin:

    @allure.title("Существующий пользователь может войти")
    def test_login_existing_user(self, registered_user):
        payload = registered_user["payload"]

        response = UserApi.login({"email": payload["email"], "password": payload["password"]})
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["user"] == {"email": payload["email"], "name": payload["name"]}
        assert body["accessToken"].startswith("Bearer ")

    @allure.title("Нельзя войти с неверным {wrong_field}")
    @pytest.mark.parametrize("wrong_field", ["email", "password"])
    def test_login_with_wrong_credentials(self, registered_user, wrong_field):
        payload = {
            "email": registered_user["payload"]["email"],
            "password": registered_user["payload"]["password"],
        }
        payload[wrong_field] = f"wrong_{random_string()}" + ("@yandex.ru" if wrong_field == "email" else "")

        response = UserApi.login(payload)

        assert response.status_code == 401
        assert response.json() == {"success": False, "message": Messages.INCORRECT_CREDENTIALS}
