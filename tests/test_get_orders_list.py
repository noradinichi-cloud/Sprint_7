import requests
import allure
from urls import Urls


class TestGetOrdersList:

    @allure.title("Получение списка заказов возвращает список заказов")
    def test_get_orders_list_success(self):
        response = requests.get(Urls.ORDERS)

        assert response.status_code == 200
        response_data = response.json()
        assert "orders" in response_data
        assert isinstance(response_data["orders"], list)
