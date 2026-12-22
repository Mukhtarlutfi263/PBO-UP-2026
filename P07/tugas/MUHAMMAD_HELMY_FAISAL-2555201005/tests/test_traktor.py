"""Pengujian untuk kelas Traktor."""

import pytest

from src.model.alat_tani import AlatTani
from src.model.traktor import Traktor


def test_traktor_merupakan_turunan_alat_tani() -> None:
    traktor = Traktor("TR-01", "Traktor Roda Dua", 150000, 8)

    assert isinstance(traktor, AlatTani)


def test_konstruktor_traktor_mengisi_data_induk() -> None:
    traktor = Traktor("TR-01", "Traktor Roda Dua", 150000, 8)

    assert traktor.kode == "TR-01"
    assert traktor.nama == "Traktor Roda Dua"
    assert traktor.tarif_harian == 150000


def test_biaya_sewa_traktor_tiga_hari() -> None:
    traktor = Traktor("TR-01", "Traktor Roda Dua", 150000, 8)

    assert traktor.biaya_sewa(3) == 750000


def test_tenaga_kuda_nol_ditolak() -> None:
    with pytest.raises(ValueError):
        Traktor("TR-01", "Traktor Roda Dua", 150000, 0)


def test_tenaga_kuda_minus_ditolak() -> None:
    with pytest.raises(ValueError):
        Traktor("TR-01", "Traktor Roda Dua", 150000, -5)