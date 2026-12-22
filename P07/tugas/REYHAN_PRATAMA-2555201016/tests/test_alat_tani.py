
import pytest
from src.model.alat_tani import AlatTani


def test_membuat_alat_tani() -> None:
    alat = AlatTani("AT-01", "Cangkul", 50000)
    assert alat.kode == "AT-01"
    assert alat.nama == "Cangkul"
    assert alat.tarif_harian == 50000


def test_kode_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani("", "Cangkul", 50000)


def test_nama_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani("AT-01", "", 50000)


def test_tarif_di_bawah_minimum_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani("AT-01", "Cangkul", 5000)


def test_tarif_di_atas_maksimum_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani("AT-01", "Cangkul", 6000000)


def test_tarif_minimum_diterima() -> None:
    alat = AlatTani("AT-01", "Cangkul", 10000)
    assert alat.tarif_harian == 10000


def test_tarif_maksimum_diterima() -> None:
    alat = AlatTani("AT-01", "Cangkul", 5000000)
    assert alat.tarif_harian == 5000000


def test_tarif_wajar() -> None:
    assert AlatTani.tarif_wajar(50000) is True
    assert AlatTani.tarif_wajar(5000) is False


def test_format_rupiah() -> None:
    assert AlatTani.format_rupiah(150000) == "Rp150.000"


def test_biaya_sewa() -> None:
    alat = AlatTani("AT-01", "Cangkul", 50000)
    assert alat.biaya_sewa(3) == 150000


def test_biaya_sewa_nol_ditolak() -> None:
    alat = AlatTani("AT-01", "Cangkul", 50000)
    with pytest.raises(ValueError):
        alat.biaya_sewa(0)


def test_denda_keterlambatan() -> None:
    alat = AlatTani("AT-01", "Cangkul", 50000)
    assert alat.denda_keterlambatan(2) == 10000


def test_denda_hari_negatif_ditolak() -> None:
    alat = AlatTani("AT-01", "Cangkul", 50000)
    with pytest.raises(ValueError):
        alat.denda_keterlambatan(-1)


def test_membaca_baris_csv() -> None:
    alat = AlatTani.dari_baris_csv("AT-02;Traktor;250000")
    assert alat.kode == "AT-02"
    assert alat.nama == "Traktor"
    assert alat.tarif_harian == 250000


def test_baris_csv_tidak_valid_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani.dari_baris_csv("AT-02;Traktor")
