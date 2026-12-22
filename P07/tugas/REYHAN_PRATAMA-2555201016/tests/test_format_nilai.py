
from src.format_nilai import format_nilai


def test_format_integer() -> None:
    assert format_nilai(150000) == "Rp150.000"


def test_format_float() -> None:
    assert format_nilai(0.825) == "82.5%"


def test_format_list() -> None:
    assert format_nilai([150000, 75000]) == "Rp150.000, Rp75.000"


def test_format_string() -> None:
    assert format_nilai("Halo") == "Halo"


def test_format_boolean() -> None:
    assert format_nilai(True) == "True"


def test_format_list_kosong() -> None:
    assert format_nilai([]) == ""
