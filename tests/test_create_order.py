import allure

from api.order_api import OrderApi
from data import INVALID_INGREDIENT_HASH, Messages


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Авторизованный пользователь может создать заказ с ингредиентами")
    def test_create_order_with_auth_and_ingredients(self, registered_user, ingredient_ids):
        ingredients = ingredient_ids[:2]

        response = OrderApi.create(ingredients, registered_user["access_token"])
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert isinstance(body["order"]["number"], int)
        assert body["order"]["owner"]["email"] == registered_user["payload"]["email"]
        assert [item["_id"] for item in body["order"]["ingredients"]] == ingredients

    @allure.title("Неавторизованный пользователь может создать заказ с ингредиентами")
    def test_create_order_without_auth(self, ingredient_ids):
        response = OrderApi.create(ingredient_ids[:2])
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert isinstance(body["order"]["number"], int)
        assert "owner" not in body["order"]

    @allure.title("Нельзя создать заказ без ингредиентов (с авторизацией)")
    def test_create_order_with_auth_without_ingredients(self, registered_user):
        response = OrderApi.create([], registered_user["access_token"])

        assert response.status_code == 400
        assert response.json() == {"success": False, "message": Messages.NO_INGREDIENTS}

    @allure.title("Нельзя создать заказ без ингредиентов (без авторизации)")
    def test_create_order_without_auth_without_ingredients(self):
        response = OrderApi.create([])

        assert response.status_code == 400
        assert response.json() == {"success": False, "message": Messages.NO_INGREDIENTS}

    @allure.title("Нельзя создать заказ с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient_hash(self, registered_user):
        response = OrderApi.create([INVALID_INGREDIENT_HASH], registered_user["access_token"])

        assert response.status_code == 500
        assert "Internal Server Error" in response.text
