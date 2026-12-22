import pytest
from src.model.pompa_air import PompaAir


def test_membuat_pompa_air() -> None:
    pompa = PompaAir("PA-01", "Pompa Air", 100000, 100)
    assert pompa.kode == "PA-01"
    assert pompa.nama == "Pompa Air"
    assert pompa.debit == 100


def test_debit_nol_ditolak() -> None:
    with pytest.raises(ValueError):
        PompaAir("PA-01", "Pompa Air", 100000, 0)


def test_debit_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        PompaAir("PA-01", "Pompa Air", 100000, -10)


def test_konsumsi_solar_harian() -> None:
    pompa = PompaAir("PA-01", "Pompa Air", 100000, 100)
    assert pompa.konsumsi_solar_harian() == 3


def test_biaya_sewa_pompa_air() -> None:
    pompa = PompaAir("PA-01", "Pompa Air", 100000, 100)
    assert pompa.biaya_sewa(2) == 242000


def test_membaca_baris_csv_pompa() -> None:
    pompa = PompaAir.dari_baris_csv("PA-02;Pompa Besar;150000;200")
    assert pompa.kode == "PA-02"
    assert pompa.nama == "Pompa Besar"
    assert pompa.tarif_harian == 150000
    assert pompa.debit == 200


def test_baris_csv_pompa_tidak_valid() -> None:
    with pytest.raises(ValueError):
        PompaAir.dari_baris_csv("PA-02;Pompa Besar;150000")


def test_biaya_tambahan_pompa_air() -> None:
    pompa = PompaAir("PA-01", "Pompa Air", 100000, 100)

    assert pompa.biaya_tambahan(2) == 42000


def test_syarat_pemakaian_pompa_air() -> None:
    pompa = PompaAir("PA-01", "Pompa Air", 100000, 100)

    assert pompa.syarat_pemakaian() == (
        "Harus tersedia bahan bakar solar yang cukup"
    )
