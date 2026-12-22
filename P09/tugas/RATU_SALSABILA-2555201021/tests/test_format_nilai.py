"""Pengujian format nilai menggunakan singledispatch."""

from src.format_nilai import sebagai_teks


def test_format_bilangan_bulat() -> None:
    assert sebagai_teks(150000) == "Rp150.000"


def test_format_bilangan_pecahan() -> None:
    assert sebagai_teks(0.25) == "25.0%"


def test_format_daftar() -> None:
    assert sebagai_teks([1000, 0.5, "Riau"]) == "Rp1.000, 50.0%, Riau"


def test_format_daftar_kosong() -> None:
    assert sebagai_teks([]) == ""


def test_format_teks_umum() -> None:
    assert sebagai_teks("Bangkinang") == "Bangkinang"


def test_format_boolean() -> None:
    assert sebagai_teks(True) == "True"
