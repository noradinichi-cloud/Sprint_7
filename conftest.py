import pytest
import requests
from urls import Urls
from helpers import generate_courier_data

@pytest.fixture
def created_courier():
    courier_data = generate_courier_data()
    requests.post(Urls.COURIER_CREATE, json=courier_data)

    yield courier_data

    try:
        login_response = requests.post(
            Urls.COURIER_LOGIN,
            json={"login": courier_data["login"], "password": courier_data["password"]},
            timeout=10
        )
        courier_id = login_response.json().get("id")
        if courier_id:
            requests.delete(f"{Urls.COURIER_DELETE}{courier_id}", timeout=10)
    except Exception:
        pass

@pytest.fixture
def courier_cleanup():
    created_data = []
    yield created_data

    for courier in created_data:
        try:
            login_response = requests.post(
                Urls.COURIER_LOGIN,
                json={"login": courier["login"], "password": courier["password"]},
                timeout=10
            )
            courier_id = login_response.json().get("id")
            if courier_id:
                requests.delete(f"{Urls.COURIER_DELETE}{courier_id}", timeout=10)
        except Exception:
            pass

@pytest.fixture
def order_cleanup():
    tracks = []
    yield tracks

    for track in tracks:
        try:
            requests.put(Urls.ORDER_CANCEL, params={"track": track}, timeout=10)
        except Exception:
            pass 