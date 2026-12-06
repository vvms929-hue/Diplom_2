import random
import string


def random_string(length=10):
    return "".join(random.choices(string.ascii_lowercase + string.digits, k=length))


def generate_user():
    return {
        "email": f"burger_{random_string()}@yandex.ru",
        "password": random_string(12),
        "name": f"User {random_string(5)}",
    }
