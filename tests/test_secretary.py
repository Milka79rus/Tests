import sys
import os

import pytest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from secretary import get_name, get_directory, add, documents, directories

# Исходные данные
initial_documents = [
    {"type": "passport", "number": "2207 876234", "name": "Василий Гупкин"},
    {"type": "invoice", "number": "11-2", "name": "Геннадий Покемонов"},
    {"type": "insurance", "number": "10006", "name": "Аристарх Павлов"},
    {"type": "driver license", "number": "5455 028765", "name": "Василий Иванов"},
]

initial_directories = {
    "1": ["2207 876234", "11-2", "5455 028765"],
    "2": ["10006"],
    "3": [],
}


@pytest.fixture(autouse=True)
def reset_data():
    documents.clear()
    documents.extend([doc.copy() for doc in initial_documents])
    directories.clear()
    for k, v in initial_directories.items():
        directories[k] = v.copy()


@pytest.mark.parametrize(
    "doc_number, expected_name",
    [
        ("2207 876234", "Василий Гупкин"),
        ("10006", "Аристарх Павлов"),
        ("0000", "Документ не найден"),
    ],
)
def test_get_name(doc_number, expected_name):
    assert get_name(doc_number) == expected_name


@pytest.mark.parametrize(
    "doc_number, expected_shelf",
    [("11-2", "1"), ("10006", "2"), ("0000", "Полки с таким документом не найдено")],
)
def test_get_directory(doc_number, expected_shelf):
    assert get_directory(doc_number) == expected_shelf


def test_add_document_success():
    result = add("international passport", "311 020203", "Александр Пушкин", 3)
    assert result == "Документ добавлен"
    assert get_name("311 020203") == "Александр Пушкин"
    assert get_directory("311 020203") == "3"


def test_add_document_wrong_shelf():
    result = add("visa", "9999", "Иван Иванов", 5)
    assert result == "Полка не существует"
    assert get_name("9999") == "Документ не найден"
