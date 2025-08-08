import requests


class YandexDiskAPIError(Exception):
    pass


class YandexDiskAPI:
    BASE_URL = "https://cloud-api.yandex.net/v1/disk"

    def __init__(self, token: str):
        self.token = token
        self.session = requests.Session()
        self.session.headers.update({"Authorization": f"OAuth {self.token}"})

    def create_folder(self, folder_name: str):
        url = f"{self.BASE_URL}/resources"
        params = {"path": folder_name}
        try:
            response = self.session.put(url, params=params)
        except requests.exceptions.RequestException as e:
            raise YandexDiskAPIError(f"Сетевая ошибка при создании папки: {e}")

        if response.status_code == 201:
            return response
        elif response.status_code == 409:
            raise YandexDiskAPIError(
                f"Папка уже существует: {response.json().get('message', '')}"
            )
        elif response.status_code == 401:
            raise YandexDiskAPIError(f"Ошибка авторизации: {response.status_code}")
        elif response.status_code == 400:
            raise YandexDiskAPIError(f"Неверный запрос: {response.status_code}")
        else:
            response.raise_for_status()
        return response

    def get_files_list(self, folder_name: str):
        url = f"{self.BASE_URL}/resources"
        params = {"path": folder_name}
        try:
            response = self.session.get(url, params=params)
        except requests.exceptions.RequestException as e:
            raise YandexDiskAPIError(f"Сетевая ошибка при получении списка файлов: {e}")

        if response.status_code == 200:
            return response
        else:
            response.raise_for_status()

    def delete_folder(self, folder_name: str):
        url = f"{self.BASE_URL}/resources"
        params = {"path": folder_name, "permanently": "true"}
        try:
            response = self.session.delete(url, params=params)
        except requests.exceptions.RequestException as e:
            raise YandexDiskAPIError(f"Сетевая ошибка при удалении папки: {e}")

        if response.status_code in (204, 202):
            return response
        else:
            response.raise_for_status()
