import pytest
from src.model.perontok import Perontok


def test_membuat_perontok() -> None:
    alat = Perontok("PR-01", "Mesin Perontok", 150000, 10)
    assert alat.kode == "PR-01"
    assert alat.nama == "Mesin Perontok"
    assert alat.kapasitas == 10


def test_kapasitas_nol_ditolak() -> None:
    with pytest.raises(ValueError):
        Perontok("PR-01", "Mesin Perontok", 150000, 0)


def test_kapasitas_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        Perontok("PR-01", "Mesin Perontok", 150000, -5)


def test_hari_ditagih_minimal_dua() -> None:
    alat = Perontok("PR-01", "Mesin Perontok", 150000, 10)
    assert alat.hari_ditagih(1) == 2


def test_hari_ditagih_normal() -> None:
    alat = Perontok("PR-01", "Mesin Perontok", 150000, 10)
    assert alat.hari_ditagih(3) == 3


def test_biaya_sewa_satu_hari_dihitung_dua_hari() -> None:
    alat = Perontok("PR-01", "Mesin Perontok", 150000, 10)
    assert alat.biaya_sewa(1) == 300000


def test_membaca_baris_csv_perontok() -> None:
    alat = Perontok.dari_baris_csv("PR-02;Perontok Besar;200000;20")
    assert alat.kode == "PR-02"
    assert alat.nama == "Perontok Besar"
    assert alat.tarif_harian == 200000
    assert alat.kapasitas == 20


def test_baris_csv_perontok_tidak_valid() -> None:
    with pytest.raises(ValueError):
        Perontok.dari_baris_csv("PR-02;Perontok Besar;200000")


def test_hari_ditagih_nol_ditolak() -> None:
    alat = Perontok("PR-01", "Mesin Perontok", 150000, 10)

    with pytest.raises(ValueError):
        alat.hari_ditagih(0)


def test_biaya_tambahan_perontok() -> None:
    alat = Perontok("PR-01", "Mesin Perontok", 150000, 10)

    assert alat.biaya_tambahan(2) == 0


def test_syarat_pemakaian_perontok() -> None:
    alat = Perontok("PR-01", "Mesin Perontok", 150000, 10)

    assert alat.syarat_pemakaian() == (
        "Kapasitas mesin harus sesuai dengan kebutuhan panen"
    )
