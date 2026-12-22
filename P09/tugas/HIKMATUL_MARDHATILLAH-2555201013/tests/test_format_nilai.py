"""Pengujian format_nilai."""

from src.format_nilai import format_nilai


def test_format_integer() -> None:
    """Bilangan bulat memakai pemisah ribuan."""
    assert format_nilai(1000000) == "1.000.000"


def test_format_float() -> None:
    """Bilangan desimal memakai format dua digit."""
    assert format_nilai(1234.5) == "1.234,50"


def test_format_string() -> None:
    """Teks dikembalikan apa adanya."""
    assert format_nilai("UPJA") == "UPJA"


def test_format_object() -> None:
    """Tipe umum dikonversi menjadi string."""
    assert format_nilai(True) == "True"
