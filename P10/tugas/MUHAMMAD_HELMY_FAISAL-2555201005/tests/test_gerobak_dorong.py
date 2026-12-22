"""Pengujian untuk kelas GerobakDorong."""

import pytest

from src.model.gerobak_dorong import GerobakDorong


def test_buat_gerobak_dorong_default() -> None:
    """Menguji pembuatan gerobak dorong dengan kode dan nama bawaan."""
    gerobak = GerobakDorong(20_000)

    assert gerobak.kode == "GD-01"
    assert gerobak.nama == "Gerobak Dorong"
    assert gerobak.biaya_sewa(3) == 60_000
    assert gerobak.keterangan() == "[GD-01] Gerobak Dorong"


def test_buat_gerobak_dorong_kustom() -> None:
    """Menguji pembuatan gerobak dengan kode dan nama khusus."""
    gerobak = GerobakDorong(25_000, kode="GD-02", nama="Gerobak Pasir")

    assert gerobak.kode == "GD-02"
    assert gerobak.nama == "Gerobak Pasir"
    assert gerobak.biaya_sewa(2) == 50_000


def test_validasi_gerobak_dorong() -> None:
    """Menguji penolakan tarif <= 0, teks kosong, dan hari negatif."""
    with pytest.raises(ValueError):
        GerobakDorong(0)

    with pytest.raises(ValueError):
        GerobakDorong(20_000, kode="  ")

    with pytest.raises(ValueError):
        GerobakDorong(20_000, nama="")

    gerobak = GerobakDorong(20_000)
    with pytest.raises(ValueError):
        gerobak.biaya_sewa(-1)