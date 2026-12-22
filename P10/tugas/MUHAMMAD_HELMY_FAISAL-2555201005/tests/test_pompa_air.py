"""Pengujian untuk kelas PompaAir."""

import pytest

from src.model.alat_tani import AlatTani
from src.model.pompa_air import PompaAir


def test_pompa_air_merupakan_turunan_alat_tani() -> None:
    """Memastikan PompaAir mewarisi AlatTani."""
    pompa = PompaAir("PA-01", "Pompa Air 3 Inci", 75000, 600)

    assert isinstance(pompa, AlatTani)


def test_konsumsi_solar_harian() -> None:
    """Memastikan perhitungan konsumsi solar per hari tepat."""
    pompa = PompaAir("PA-01", "Pompa Air 3 Inci", 75000, 600)

    assert pompa.konsumsi_solar_harian() == 18


def test_biaya_sewa_pompa_satu_hari() -> None:
    """Memastikan total biaya sewa 1 hari mencakup tarif dasar dan solar."""
    pompa = PompaAir("PA-01", "Pompa Air 3 Inci", 75000, 600)

    assert pompa.biaya_tambahan(1) == 126000
    assert pompa.biaya_sewa(1) == 201000


def test_biaya_sewa_pompa_tiga_hari() -> None:
    """Memastikan total biaya sewa 3 hari mencakup tarif dasar dan solar."""
    pompa = PompaAir("PA-01", "Pompa Air 3 Inci", 75000, 600)

    assert pompa.biaya_tambahan(3) == 378000
    assert pompa.biaya_sewa(3) == 603000


def test_syarat_pemakaian_pompa_air() -> None:
    """Memastikan pompa air memiliki keterangan syarat pemakaian."""
    pompa = PompaAir("PA-01", "Pompa Air 3 Inci", 75000, 600)

    assert "solar" in pompa.syarat_pemakaian().lower()


def test_debit_nol_ditolak() -> None:
    """Memastikan debit 0 ditolak."""
    with pytest.raises(ValueError):
        PompaAir("PA-01", "Pompa Air 3 Inci", 75000, 0)


def test_debit_minus_ditolak() -> None:
    """Memastikan debit negatif ditolak."""
    with pytest.raises(ValueError):
        PompaAir("PA-01", "Pompa Air 3 Inci", 75000, -10)