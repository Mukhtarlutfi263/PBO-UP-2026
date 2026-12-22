"""Pengujian pemformat nilai dengan singledispatch."""

from src.format_nilai import sebagai_teks


def test_format_bilangan_bulat() -> None:
    assert sebagai_teks(1500000) == "Rp1.500.000"

def test_format_bilangan_bulat_nol() -> None:
    assert sebagai_teks(0) == "Rp0"

def test_format_bilangan_bulat_negatif() -> None:
    assert sebagai_teks(-2500) == "Rp-2.500"

def test_format_persentase() -> None:
    assert sebagai_teks(0.25) == "25.0%"

def test_format_persentase_nol() -> None:
    assert sebagai_teks(0.0) == "0.0%"

def test_format_persentase_desimal() -> None:
    assert sebagai_teks(0.125) == "12.5%"

def test_format_daftar_bilangan() -> None:
    assert sebagai_teks([1000, 2000, 3000]) == (
        "Rp1.000, Rp2.000, Rp3.000"
    )

def test_format_daftar_kosong() -> None:
    assert sebagai_teks([]) == ""

def test_format_daftar_campuran() -> None:
    assert sebagai_teks([1000, 0.5, "Selesai"]) == (
        "Rp1.000, 50.0%, Selesai"
    )

def test_format_teks_umum() -> None:
    assert sebagai_teks("PBO P07") == "PBO P07"

def test_format_boolean() -> None:
    assert sebagai_teks(True) == "Rp1"

def test_format_tuple_umum() -> None:
    assert sebagai_teks((1, 2, 3)) == "(1, 2, 3)"
