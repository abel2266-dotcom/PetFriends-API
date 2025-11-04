
import requests

BASE_URL = "http://example.com/api"
API_KEY = "valid_api_key"

def test_large_value_param():
    res = requests.get(f"{BASE_URL}/method", params={"value": 10**10}, headers={"Authorization": API_KEY})
    assert res.status_code == 400 or res.status_code == 422  # ожидаем ошибку из-за большого значения

def test_missing_required_param():
    res = requests.get(f"{BASE_URL}/method", headers={"Authorization": API_KEY})
    assert res.status_code == 400  # обычно Bad Request при отсутствии обязательного параметра

def test_wrong_type_param():
    res = requests.get(f"{BASE_URL}/method", params={"value": "invalid_string"}, headers={"Authorization": API_KEY})
    assert res.status_code == 400

def test_invalid_date_format():
    res = requests.get(f"{BASE_URL}/method", params={"date": "32-13-2020"}, headers={"Authorization": API_KEY})
    assert res.status_code == 400

def test_empty_param():
    res = requests.get(f"{BASE_URL}/method", params={"value": ""}, headers={"Authorization": API_KEY})
    assert res.status_code == 400

def test_invalid_api_key():
    res = requests.get(f"{BASE_URL}/method", headers={"Authorization": "wrong_key"})
    assert res.status_code == 401 or res.status_code == 403  # Unauthorized или Forbidden

def test_missing_auth_header():
    res = requests.get(f"{BASE_URL}/method")
    assert res.status_code == 401

def test_unsupported_http_method():
    res = requests.post(f"{BASE_URL}/method", headers={"Authorization": API_KEY})
    assert res.status_code == 405  # Method Not Allowed

def test_param_out_of_range():
    res = requests.get(f"{BASE_URL}/method", params={"value": -5}, headers={"Authorization": API_KEY})
    assert res.status_code == 400

def test_access_protected_resource_without_rights():
    res = requests.get(f"{BASE_URL}/protected_method", headers={"Authorization": API_KEY})
    assert res.status_code == 403
