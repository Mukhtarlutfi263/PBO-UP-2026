"""Pengujian untuk kelas Traktor."""

import pytest

from src.model.alat_tani import AlatTani
from src.model.traktor import Traktor


def test_traktor_merupakan_turunan_alat_tani() -> None:
    """Memastikan Traktor mewarisi AlatTani."""
    traktor = Traktor("TR-01", "Traktor Roda Dua", 150000, 8)
    assert isinstance(traktor, AlatTani)


def test_konstruktor_traktor_mengisi_data_induk() -> None:
    """Memastikan atribut induk terisi dengan benar."""
    traktor = Traktor("TR-01", "Traktor Roda Dua", 150000, 8)

    assert traktor.kode == "TR-01"
    assert traktor.nama == "Traktor Roda Dua"
    assert traktor.tarif_harian == 150000


def test_biaya_sewa_traktor_tiga_hari() -> None:
    """Memastikan total biaya sewa 3 hari mencakup ongkos operator."""
    traktor = Traktor("TR-01", "Traktor Roda Dua", 150000, 8)

    assert traktor.biaya_tambahan(3) == 300000
    assert traktor.biaya_sewa(3) == 750000


def test_syarat_pemakaian_traktor() -> None:
    """Memastikan traktor memiliki keterangan syarat pemakaian."""
    traktor = Traktor("TR-01", "Traktor Roda Dua", 150000, 8)
    assert "petugas upja" in traktor.syarat_pemakaian().lower()


def test_tenaga_kuda_nol_ditolak() -> None:
    """Tenaga kuda 0 harus ditolak."""
    with pytest.raises(ValueError):
        Traktor("TR-01", "Traktor Roda Dua", 150000, 0)


def test_tenaga_kuda_minus_ditolak() -> None:
    """Tenaga kuda negatif harus ditolak."""
    with pytest.raises(ValueError):
        Traktor("TR-01", "Traktor Roda Dua", 150000, -5)


def test_dari_baris_csv_traktor() -> None:
    """Membuat objek Traktor dari format teks CSV 4 bagian."""
    traktor = Traktor.dari_baris_csv("TR-02;Traktor Besar;200000;12")
    assert traktor.kode == "TR-02"
    assert traktor.biaya_sewa(1) == 300000