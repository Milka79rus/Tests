import os
import sys
import uuid
import pytest
import requests
from unittest.mock import patch
from dotenv import load_dotenv
from typing import Optional

# Подключаем родительскую директорию
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from yandex_disk_api import YandexDiskAPI, YandexDiskAPIError

# Загружаем переменные окружения
load_dotenv()
TOKEN: Optional[str] = os.getenv("YANDEX_TOKEN")

if TOKEN is None:
    pytest.skip("YANDEX_TOKEN environment variable is not set", allow_module_level=True)


# Фикстура для API
@pytest.fixture
def api():
    return YandexDiskAPI(token=TOKEN)


# Уникальное имя папки
@pytest.fixture
def unique_folder_name():
    return f"test_folder_{uuid.uuid4().hex[:8]}"


# Успешное создание папки
def test_create_folder_success(api, unique_folder_name):
    try:
        api.create_folder(unique_folder_name)
        folder_info = api.get_files_list(unique_folder_name).json()
        assert folder_info["name"] == unique_folder_name
        assert folder_info["type"] == "dir"
    finally:
        api.delete_folder(unique_folder_name)


# Создание папки с дубликатом
def test_create_folder_duplicate(api, unique_folder_name):
    try:
        api.create_folder(unique_folder_name)
        with pytest.raises(YandexDiskAPIError) as exc_info:
            api.create_folder(unique_folder_name)
        assert "уже существует" in str(exc_info.value)
    finally:
        api.delete_folder(unique_folder_name)


# Неавторизованный доступ
def test_create_folder_unauthorized():
    api = YandexDiskAPI(token="invalid_token")
    with pytest.raises(YandexDiskAPIError) as exc_info:
        api.create_folder("unauthorized_test")
    assert "401" in str(exc_info.value)


# Некорректное имя папки
def test_create_folder_invalid_name(api):
    with pytest.raises(YandexDiskAPIError) as exc_info:
        api.create_folder("invalid/name*")
    # Проверяем, что это ошибка запроса или что в сообщении говорится про недопустимый путь
    assert "Неверный запрос" in str(exc_info.value) or "не существует" in str(
        exc_info.value
    )


# Проверка обработки сетевой ошибки
def test_network_issues(api, unique_folder_name):
    with patch.object(
        api.session,
        "put",
        side_effect=requests.exceptions.ConnectionError("Simulated network error"),
    ):
        with pytest.raises(YandexDiskAPIError) as exc_info:
            api.create_folder(unique_folder_name)
        assert "Сетевая ошибка" in str(exc_info.value)
