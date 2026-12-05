import random
import string


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def generate_courier_data():
    return {
        "login": generate_random_string(),
        "password": generate_random_string(),
        "firstName": generate_random_string()
    }


def get_order_payload(colors=None):
    payload = {
        "firstName": "Иван",
        "lastName": "Иванов",
        "address": "Москва, ул. Ленина, 1",
        "metroStation": 4,
        "phone": "+7 999 123 45 67",
        "rentTime": 3,
        "deliveryDate": "2026-12-10",
        "comment": "Тестовый заказ"
    }
    if colors is not None:
        payload["color"] = colors
    return payload
