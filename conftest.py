import pytest

from api.order_api import OrderApi
from api.user_api import UserApi
from helpers import generate_user


@pytest.fixture
def new_user():
    # данные нового пользователя, если тест его зарегистрировал — удаляем
    payload = generate_user()
    yield payload
    response = UserApi.login(payload)
    if response.status_code == 200:
        UserApi.delete(response.json()["accessToken"])


@pytest.fixture
def registered_user():
    # уже зарегистрированный пользователь + токен, после теста удаляем
    payload = generate_user()
    response = UserApi.register(payload)
    access_token = response.json()["accessToken"]
    yield {"payload": payload, "access_token": access_token}
    UserApi.delete(access_token)


@pytest.fixture(scope="session")
def ingredient_ids():
    # id всех ингредиентов, берём один раз на весь прогон
    data = OrderApi.get_ingredients().json()["data"]
    return [ingredient["_id"] for ingredient in data]
