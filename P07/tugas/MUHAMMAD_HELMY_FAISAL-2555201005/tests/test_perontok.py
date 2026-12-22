"""Pengujian untuk kelas Perontok."""

import pytest

from src.model.alat_tani import AlatTani
from src.model.perontok import Perontok


def test_perontok_merupakan_turunan_alat_tani() -> None:
    perontok = Perontok("PR-01", "Mesin Perontok Padi", 200000, 900)

    assert isinstance(perontok, AlatTani)


def test_hari_ditagih_minimum_dua_hari() -> None:
    perontok = Perontok("PR-01", "Mesin Perontok Padi", 200000, 900)

    assert perontok.hari_ditagih(1) == 2
    assert perontok.hari_ditagih(2) == 2
    assert perontok.hari_ditagih(3) == 3


def test_biaya_sewa_satu_hari_ditagih_dua_hari() -> None:
    perontok = Perontok("PR-01", "Mesin Perontok Padi", 200000, 900)

    assert perontok.biaya_sewa(1) == 400000


def test_biaya_sewa_tiga_hari() -> None:
    perontok = Perontok("PR-01", "Mesin Perontok Padi", 200000, 900)

    assert perontok.biaya_sewa(3) == 600000


def test_tarif_induk_minus_tetap_ditolak() -> None:
    with pytest.raises(ValueError):
        Perontok("PR-01", "Mesin Perontok Padi", -5000, 900)