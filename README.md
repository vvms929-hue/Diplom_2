Диплом, задание 2: API-тесты Stellar Burgers

Сервис: https://stellarburgers.education-services.ru/
Документация API: https://code.s3.yandex.net/qa-automation-engineer/python-full/diploma/Api-Stellar_Burgers.pdf

Что проверяют тесты
- Создание пользователя: уникальный, уже зарегистрированный, без email / пароля / имени
- Логин: существующий пользователь, неверный email, неверный пароль, неверные email и пароль сразу
- Создание заказа: с авторизацией и без, с ингредиентами, без ингредиентов, с неверным хешем ингредиента

Пользователей, которых создают тесты, после теста удаляю.
Проверяю код ответа и тело ответа, у каждого теста есть allure.title, у запросов — allure.step.

Где что лежит
- api/ — запросы к ручкам (UserApi, OrderApi)
- tests/ — тесты, по файлу на ручку
- conftest.py — фикстуры: новый пользователь, зарегистрированный пользователь, id ингредиентов
- data.py — адреса ручек и тексты ошибок, helpers.py — генерация email, пароля и имени
- allure_results/ — результаты для Allure

Запуск
pip install -r requirements.txt
pytest
allure serve allure_results
