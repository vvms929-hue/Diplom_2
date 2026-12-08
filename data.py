BASE_URL = "https://stellarburgers.education-services.ru/api"


# Ручки API
class Endpoints:
    REGISTER = f"{BASE_URL}/auth/register"
    LOGIN = f"{BASE_URL}/auth/login"
    USER = f"{BASE_URL}/auth/user"
    INGREDIENTS = f"{BASE_URL}/ingredients"
    ORDERS = f"{BASE_URL}/orders"


# Тексты ошибок из ответов
class Messages:
    USER_EXISTS = "User already exists"
    REQUIRED_FIELDS = "Email, password and name are required fields"
    INCORRECT_CREDENTIALS = "email or password are incorrect"
    NO_INGREDIENTS = "Ingredient ids must be provided"
    SERVER_ERROR = "Internal Server Error"


INVALID_INGREDIENT_HASH = "invalid-ingredient-hash"

# заведомо неверные данные для входа
WRONG_EMAIL = "wrong_email_stellar@yandex.ru"
WRONG_PASSWORD = "wrong_password_123"
