import pytest
import requests
import allure
from urls import Urls
from helpers import generate_random_string


class TestLoginCourier:

    @allure.title("Успешная авторизация курьера возвращает его id")
    def test_login_courier_success(self, created_courier):
        payload = {
            "login": created_courier["login"],
            "password": created_courier["password"]
        }
        response = requests.post(Urls.COURIER_LOGIN, json=payload)

        assert response.status_code == 200
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)

    @allure.title("Ошибка авторизации при неверном логине или пароле")
    @pytest.mark.parametrize("wrong_field", ["login", "password"])
    def test_login_courier_wrong_credentials_error(self, created_courier, wrong_field):
        payload = {
            "login": created_courier["login"],
            "password": created_courier["password"]
        }
        payload[wrong_field] = generate_random_string()

        response = requests.post(Urls.COURIER_LOGIN, json=payload)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Ошибка авторизации при пустом обязательном поле")
    @pytest.mark.parametrize("empty_field", ["login", "password"])
    def test_login_courier_empty_field_error(self, created_courier, empty_field):
        payload = {
            "login": created_courier["login"],
            "password": created_courier["password"]
        }
        payload[empty_field] = ""

        response = requests.post(Urls.COURIER_LOGIN, json=payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"

    @allure.title("Ошибка авторизации под несуществующим пользователем")
    def test_login_nonexistent_courier_error(self):
        payload = {
            "login": generate_random_string(),
            "password": generate_random_string()
        }
        response = requests.post(Urls.COURIER_LOGIN, json=payload)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"
