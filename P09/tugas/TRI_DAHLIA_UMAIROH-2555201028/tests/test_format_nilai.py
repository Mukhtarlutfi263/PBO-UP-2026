import pytest

from src.format_nilai import sebagai_teks


def test_format_integer() -> None:
    assert sebagai_teks(150000) == "Rp150.000"


def test_format_integer_nol() -> None:
    assert sebagai_teks(0) == "Rp0"


def test_format_float() -> None:
    assert sebagai_teks(0.25) == "25.0%"


def test_format_float_seratus_persen() -> None:
    assert sebagai_teks(1.0) == "100.0%"


def test_format_string() -> None:
    assert sebagai_teks("Traktor") == "Traktor"


def test_format_list_integer() -> None:
    assert sebagai_teks([10000, 20000]) == "Rp10.000, Rp20.000"


def test_format_list_campuran() -> None:
    assert sebagai_teks([10000, "Pompa", 0.5]) == (
        "Rp10.000, Pompa, 50.0%"
    )


def test_format_list_kosong() -> None:
    assert sebagai_teks([]) == ""