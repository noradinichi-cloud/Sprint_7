import pytest
import requests
import allure
from urls import Urls
from helpers import get_order_payload


class TestCreateOrder:

    @allure.title("Создание заказа с разными вариантами цвета: {colors}")
    @pytest.mark.parametrize("colors", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_colors_success(self, colors, order_cleanup):
        payload = get_order_payload(colors=colors)
        response = requests.post(Urls.ORDERS, json=payload)

        assert response.status_code == 201
        response_data = response.json()
        assert "track" in response_data
        assert isinstance(response_data["track"], int)

        order_cleanup.append(response_data["track"])
