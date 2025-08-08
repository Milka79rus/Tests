import sys
import os
import pytest

# Добавляем путь, чтобы Python нашёл модуль
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from brave_sysadmin import solve


@pytest.mark.parametrize(
    "models, available, manufacturers, expected",
    [
        (
            ["480 ГБ Kingston A400", "500 ГБ Samsung 870 EVO"],
            [1, 1],
            ["Samsung"],
            (["500 ГБ Samsung 870 EVO"], 1),
        ),
        (
            ["480 ГБ Kingston", "500 ГБ Samsung", "256 ГБ WD"],
            [1, 0, 1],
            ["Samsung", "WD"],
            (["256 ГБ WD"], 1),
        ),
        (
            ["ADATA SU650", "Apacer AS350", "Kingston A400"],
            [1, 1, 1],
            ["Samsung"],
            ([], 0),
        ),
        (["WD Green", "WD Red SA500"], [1, 0], ["WD"], (["WD Green"], 1)),
        ([], [], ["WD"], ([], 0)),
    ],
)
def test_solve(models, available, manufacturers, expected):
    assert solve(models, available, manufacturers) == expected
