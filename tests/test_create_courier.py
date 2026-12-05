import pytest
import requests
import allure
from urls import Urls
from helpers import generate_courier_data


class TestCreateCourier:

    @allure.title("Успешное создание курьера с валидными данными")
    def test_create_courier_success(self, courier_cleanup):
        payload = generate_courier_data()
        courier_cleanup.append(payload)

        response = requests.post(Urls.COURIER_CREATE, json=payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier_error(self, created_courier):
        response = requests.post(Urls.COURIER_CREATE, json=created_courier)

        assert response.status_code == 409
        assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."


    @allure.title("Ошибка при создании курьера без обязательного поля")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_required_field_error(self, missing_field):
        payload = generate_courier_data()
        del payload[missing_field]

        response = requests.post(Urls.COURIER_CREATE, json=payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"
