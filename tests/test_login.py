import allure
import pytest

from api.user_api import UserApi
from data import WRONG_EMAIL, WRONG_PASSWORD, Messages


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

    @allure.title("Нельзя войти, если неверный {wrong_field}")
    @pytest.mark.parametrize(
        "wrong_field, wrong_value",
        [("email", WRONG_EMAIL), ("password", WRONG_PASSWORD)],
        ids=["email", "password"],
    )
    def test_login_with_one_wrong_field(self, registered_user, wrong_field, wrong_value):
        payload = {
            "email": registered_user["payload"]["email"],
            "password": registered_user["payload"]["password"],
        }
        payload[wrong_field] = wrong_value

        response = UserApi.login(payload)

        assert response.status_code == 401
        assert response.json() == {"success": False, "message": Messages.INCORRECT_CREDENTIALS}

    @allure.title("Нельзя войти с неверными логином и паролем")
    def test_login_with_wrong_email_and_password(self):
        response = UserApi.login({"email": WRONG_EMAIL, "password": WRONG_PASSWORD})

        assert response.status_code == 401
        assert response.json() == {"success": False, "message": Messages.INCORRECT_CREDENTIALS}
