import pytest

from src.model.alat_tani import AlatTani
from src.model.traktor import Traktor


def buat_alat(
    kode: str = "AT01",
    nama: str = "Traktor",
    tarif: int = 100_000,
) -> Traktor:
    return Traktor(kode, nama, tarif, 8)


def test_alat_tani_abstrak_tidak_dapat_dibuat() -> None:
    with pytest.raises(TypeError):
        AlatTani("AT01", "Traktor", 100_000)  # type: ignore[abstract]

def test_alat_tani_valid() -> None:
    alat = buat_alat()
    assert alat.kode == "AT01"
    assert alat.nama == "Traktor"
    assert alat.tarif_harian == 100_000


def test_kode_read_only() -> None:
    alat = buat_alat()
    with pytest.raises(AttributeError):
        alat.kode = "AT02"  # type: ignore[misc]


def test_nama_read_only() -> None:
    alat = buat_alat()
    with pytest.raises(AttributeError):
        alat.nama = "Mesin"  # type: ignore[misc]


def test_tarif_nol_ditolak() -> None:
    with pytest.raises(ValueError):
        buat_alat(tarif=0)


def test_tarif_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        buat_alat(tarif=-1000)


def test_tarif_terlalu_besar_ditolak() -> None:
    with pytest.raises(ValueError):
        buat_alat(tarif=5_000_001)


def test_tarif_bisa_diubah_valid() -> None:
    alat = buat_alat()
    alat.tarif_harian = 200_000
    assert alat.tarif_harian == 200_000


def test_tarif_baru_nol_ditolak() -> None:
    alat = buat_alat()
    with pytest.raises(ValueError):
        alat.tarif_harian = 0


def test_tarif_wajar_valid() -> None:
    assert AlatTani.tarif_wajar(100_000) is True


def test_tarif_wajar_batas_minimum() -> None:
    assert AlatTani.tarif_wajar(AlatTani.TARIF_MINIMUM) is True


def test_tarif_wajar_batas_maksimum() -> None:
    assert AlatTani.tarif_wajar(AlatTani.TARIF_MAKSIMUM) is True


def test_tarif_wajar_di_bawah_minimum() -> None:
    assert AlatTani.tarif_wajar(9999) is False


def test_tarif_wajar_di_atas_maksimum() -> None:
    assert AlatTani.tarif_wajar(5_000_001) is False


def test_format_rupiah() -> None:
    assert AlatTani.format_rupiah(100_000) == "Rp100.000"


def test_format_rupiah_jutaan() -> None:
    assert AlatTani.format_rupiah(1_500_000) == "Rp1.500.000"


def test_jumlah_terdaftar() -> None:
    awal = AlatTani.jumlah_terdaftar()
    buat_alat()
    assert AlatTani.jumlah_terdaftar() == awal + 1


def test_dari_baris_csv_valid() -> None:
    alat = AlatTani.dari_baris_csv("AT03;Traktor;100000")
    assert isinstance(alat, Traktor)
    assert alat.kode == "AT03"
    assert alat.nama == "Traktor"
    assert alat.tarif_harian == 100_000


def test_dari_baris_csv_bagian_tidak_valid() -> None:
    with pytest.raises(ValueError):
        AlatTani.dari_baris_csv("AT03;Traktor")


def test_dari_baris_csv_tarif_bukan_angka() -> None:
    with pytest.raises(ValueError):
        AlatTani.dari_baris_csv("AT03;Traktor;mahal")


def test_denda_keterlambatan() -> None:
    alat = buat_alat()
    assert alat.denda_keterlambatan(2) == 20_000


def test_denda_nol_hari() -> None:
    alat = buat_alat()
    assert alat.denda_keterlambatan(0) == 0


def test_denda_hari_negatif_ditolak() -> None:
    alat = buat_alat()
    with pytest.raises(ValueError):
        alat.denda_keterlambatan(-1)
