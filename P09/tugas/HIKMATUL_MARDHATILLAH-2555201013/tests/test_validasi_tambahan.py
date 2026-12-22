
"""Tes tambahan untuk validasi dan perilaku AlatTani."""

import pytest
from src.model.alat_tani import AlatTani


class AlatTaniUji(AlatTani):
    """Kelas konkret untuk pengujian validasi."""

    def biaya_tambahan(self, _jumlah_hari: int) -> int:
        """Mengembalikan biaya tambahan nol."""
        return 0

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan alat."""
        return "Tidak ada syarat khusus."


def test_kode_spasi_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTaniUji("   ", "Traktor", 100_000)


def test_nama_kosong_dapat_dibuat() -> None:
    alat = AlatTaniUji("A20", "", 100_000)
    assert alat.nama == ""


def test_kode_dapat_diakses() -> None:
    alat = AlatTaniUji("A21", "Traktor", 100_000)
    assert alat.kode == "A21"


def test_nama_dapat_diakses() -> None:
    alat = AlatTaniUji("A22", "Pompa", 75_000)
    assert alat.nama == "Pompa"


def test_kode_tidak_memiliki_setter() -> None:
    alat = AlatTaniUji("A23", "Traktor", 100_000)
    with pytest.raises(AttributeError):
        alat.kode = "A24"  # type: ignore[misc]


def test_nama_tidak_memiliki_setter() -> None:
    alat = AlatTaniUji("A25", "Pompa", 75_000)
    with pytest.raises(AttributeError):
        alat.nama = "Nama Baru"  # type: ignore[misc]


def test_tarif_minimum_diterima() -> None:
    alat = AlatTaniUji("A26", "Traktor", 10_000)
    assert alat.tarif_harian == 10_000


def test_tarif_maksimum_diterima() -> None:
    alat = AlatTaniUji("A27", "Traktor", 5_000_000)
    assert alat.tarif_harian == 5_000_000


def test_tarif_di_bawah_minimum_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTaniUji("A28", "Traktor", 9_999)


def test_tarif_di_atas_maksimum_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTaniUji("A29", "Traktor", 5_000_001)


def test_setter_tarif_valid() -> None:
    alat = AlatTaniUji("A30", "Traktor", 100_000)
    alat.tarif_harian = 200_000
    assert alat.tarif_harian == 200_000


def test_setter_tarif_minimum() -> None:
    alat = AlatTaniUji("A31", "Traktor", 100_000)
    alat.tarif_harian = 10_000
    assert alat.tarif_harian == 10_000


def test_setter_tarif_maksimum() -> None:
    alat = AlatTaniUji("A32", "Traktor", 100_000)
    alat.tarif_harian = 5_000_000
    assert alat.tarif_harian == 5_000_000


def test_setter_tarif_invalid() -> None:
    alat = AlatTaniUji("A33", "Traktor", 100_000)
    with pytest.raises(ValueError):
        alat.tarif_harian = 9_000


def test_setter_tarif_invalid_maksimum() -> None:
    alat = AlatTaniUji("A34", "Traktor", 100_000)
    with pytest.raises(ValueError):
        alat.tarif_harian = 5_000_001


def test_tarif_wajar_minimum() -> None:
    assert AlatTani.tarif_wajar(10_000) is True


def test_tarif_wajar_maksimum() -> None:
    assert AlatTani.tarif_wajar(5_000_000) is True


def test_tarif_wajar_nol() -> None:
    assert AlatTani.tarif_wajar(0) is False


def test_format_rupiah_nol() -> None:
    assert AlatTani.format_rupiah(0) == "Rp0"


def test_format_rupiah_ribuan() -> None:
    assert AlatTani.format_rupiah(1_000) == "Rp1.000"


def test_format_rupiah_jutaan() -> None:
    assert AlatTani.format_rupiah(1_000_000) == "Rp1.000.000"


def test_biaya_sewa_nol_hari() -> None:
    alat = AlatTaniUji("A35", "Traktor", 100_000)
    assert alat.biaya_sewa(0) == 0


def test_biaya_sewa_lima_hari() -> None:
    alat = AlatTaniUji("A36", "Traktor", 100_000)
    assert alat.biaya_sewa(5) == 500_000


def test_denda_nol_hari() -> None:
    alat = AlatTaniUji("A37", "Traktor", 100_000)
    assert alat.denda_keterlambatan(0) == 0


def test_denda_satu_hari() -> None:
    alat = AlatTaniUji("A38", "Traktor", 100_000)
    assert alat.denda_keterlambatan(1) == 10_000


def test_denda_lima_hari() -> None:
    alat = AlatTaniUji("A39", "Traktor", 100_000)
    assert alat.denda_keterlambatan(5) == 50_000


def test_denda_tarif_tidak_bulat() -> None:
    alat = AlatTaniUji("A40", "Traktor", 15_000)
    assert alat.denda_keterlambatan(1) == 1_500


def test_csv_spasi_dibersihkan() -> None:
    alat = AlatTaniUji.dari_baris_csv(" A41 ; Traktor ; 100000 ")
    assert alat.kode == "A41"
    assert alat.nama == "Traktor"
    assert alat.tarif_harian == 100_000


def test_csv_bagian_berlebih_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTaniUji.dari_baris_csv("A42;Traktor;100000;Extra")


def test_csv_tarif_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTaniUji.dari_baris_csv("A43;Traktor;-100000")


def test_csv_tarif_desimal_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTaniUji.dari_baris_csv("A44;Traktor;100000.5")


def test_csv_tarif_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTaniUji.dari_baris_csv("A45;Traktor;")


def test_objek_sama_kode_hash_sama() -> None:
    alat1 = AlatTaniUji("A46", "Traktor", 100_000)
    alat2 = AlatTaniUji("A46", "Pompa", 75_000)
    assert hash(alat1) == hash(alat2)


def test_objek_dapat_digunakan_dalam_set() -> None:
    alat1 = AlatTaniUji("A47", "Traktor", 100_000)
    alat2 = AlatTaniUji("A47", "Pompa", 75_000)
    assert len({alat1, alat2}) == 1
