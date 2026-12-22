"""Pengujian untuk kelas Perontok."""

import pytest

from src.model.alat_tani import AlatTani
from src.model.perontok import Perontok


def test_perontok_merupakan_turunan_alat_tani() -> None:
    """Memastikan Perontok mewarisi AlatTani."""
    perontok = Perontok("PR-01", "Mesin Perontok Padi", 200000, 900)

    assert isinstance(perontok, AlatTani)


def test_hari_ditagih_minimum_dua_hari() -> None:
    """Memastikan sewa di bawah 2 hari tetap ditagih 2 hari."""
    perontok = Perontok("PR-01", "Mesin Perontok Padi", 200000, 900)

    assert perontok.hari_ditagih(1) == 2
    assert perontok.hari_ditagih(2) == 2
    assert perontok.hari_ditagih(3) == 3


def test_biaya_sewa_satu_hari_ditagih_dua_hari() -> None:
    """Memastikan biaya sewa 1 hari dihitung untuk 2 hari."""
    perontok = Perontok("PR-01", "Mesin Perontok Padi", 200000, 900)

    assert perontok.biaya_tambahan(1) == 0
    assert perontok.biaya_sewa(1) == 400000


def test_biaya_sewa_tiga_hari() -> None:
    """Memastikan biaya sewa 3 hari dihitung sesuai jumlah hari."""
    perontok = Perontok("PR-01", "Mesin Perontok Padi", 200000, 900)

    assert perontok.biaya_sewa(3) == 600000


def test_syarat_pemakaian_perontok() -> None:
    """Memastikan perontok memiliki keterangan syarat pemakaian."""
    perontok = Perontok("PR-01", "Mesin Perontok Padi", 200000, 900)

    assert "2 hari" in perontok.syarat_pemakaian()


def test_tarif_induk_minus_tetap_ditolak() -> None:
    """Memastikan tarif negatif tetap ditolak oleh konstruktor induk."""
    with pytest.raises(ValueError):
        Perontok("PR-01", "Mesin Perontok Padi", -5000, 900)


def test_jumlah_hari_minus_ditolak() -> None:
    """Memastikan jumlah hari negatif ditolak lewat validasi induk."""
    perontok = Perontok("PR-01", "Mesin Perontok Padi", 200000, 900)

    with pytest.raises(ValueError):
        perontok.biaya_sewa(-1)