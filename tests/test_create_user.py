import allure
import pytest

from api.user_api import UserApi
from data import Messages
from helpers import generate_user_without_field


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Можно создать уникального пользователя")
    def test_create_unique_user(self, new_user):
        response = UserApi.register(new_user)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["user"] == {"email": new_user["email"], "name": new_user["name"]}
        assert body["accessToken"].startswith("Bearer ")
        assert body["refreshToken"]

    @allure.title("Нельзя создать пользователя, который уже зарегистрирован")
    def test_create_existing_user(self, registered_user):
        response = UserApi.register(registered_user["payload"])

        assert response.status_code == 403
        assert response.json() == {"success": False, "message": Messages.USER_EXISTS}

    @allure.title("Нельзя создать пользователя без поля {missing_field}")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_without_required_field(self, missing_field):
        payload = generate_user_without_field(missing_field)

        response = UserApi.register(payload)

        assert response.status_code == 403
        assert response.json() == {"success": False, "message": Messages.REQUIRED_FIELDS}
