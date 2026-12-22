
"""Pengujian untuk model AlatTani."""

import pytest
from src.model.alat_tani import AlatTani


class AlatTaniUji(AlatTani):
    """Kelas konkret untuk menguji perilaku dasar AlatTani."""

    def biaya_tambahan(self, _jumlah_hari: int) -> int:
        """Tidak ada biaya tambahan pada alat uji."""
        return 0

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan alat uji."""
        return "Tidak ada syarat khusus."


def test_data_alat_tani() -> None:
    alat = AlatTaniUji("A01", "Traktor", 100_000)

    assert alat.kode == "A01"
    assert alat.nama == "Traktor"
    assert alat.tarif_harian == 100_000


def test_tarif_wajar() -> None:
    assert AlatTani.tarif_wajar(10_000)
    assert AlatTani.tarif_wajar(5_000_000)
    assert not AlatTani.tarif_wajar(9_999)
    assert not AlatTani.tarif_wajar(5_000_001)


def test_format_rupiah() -> None:
    assert AlatTani.format_rupiah(100_000) == "Rp100.000"


def test_biaya_sewa() -> None:
    alat = AlatTaniUji("A02", "Pompa", 75_000)
    assert alat.biaya_sewa(3) == 225_000


def test_denda_keterlambatan() -> None:
    alat = AlatTaniUji("A03", "Traktor", 100_000)
    assert alat.denda_keterlambatan(2) == 20_000


def test_denda_tidak_boleh_minus() -> None:
    alat = AlatTaniUji("A04", "Pompa", 75_000)

    with pytest.raises(ValueError):
        alat.denda_keterlambatan(-1)


def test_keterangan() -> None:
    alat = AlatTaniUji("A05", "Traktor", 100_000)
    assert alat.keterangan() == "[A05] Traktor \u2014 Rp100.000/hari"


def test_str() -> None:
    alat = AlatTaniUji("A06", "Pompa", 75_000)
    assert str(alat) == "A06 - Pompa"


def test_eq_dan_hash() -> None:
    alat1 = AlatTaniUji("A07", "Traktor", 100_000)
    alat2 = AlatTaniUji("A07", "Traktor berbeda", 200_000)
    alat3 = AlatTaniUji("A08", "Pompa", 75_000)

    assert alat1 == alat2
    assert hash(alat1) == hash(alat2)
    assert alat1 != alat3


def test_repr() -> None:
    alat = AlatTaniUji("A09", "Pompa", 75_000)

    assert repr(alat) == (
        "AlatTaniUji(kode='A09', nama='Pompa', tarif_harian=75000)"
    )


def test_tarif_invalid() -> None:
    with pytest.raises(ValueError):
        AlatTaniUji("A10", "Traktor", 5_000)

    with pytest.raises(ValueError):
        AlatTaniUji("A11", "Traktor", 6_000_000)


def test_kode_kosong() -> None:
    with pytest.raises(ValueError):
        AlatTaniUji("", "Traktor", 100_000)


def test_dari_baris_csv() -> None:
    alat = AlatTaniUji.dari_baris_csv("A12;Traktor;100000")

    assert alat.kode == "A12"
    assert alat.nama == "Traktor"
    assert alat.tarif_harian == 100_000


def test_csv_invalid() -> None:
    with pytest.raises(ValueError):
        AlatTaniUji.dari_baris_csv("A13;Traktor")

    with pytest.raises(ValueError):
        AlatTaniUji.dari_baris_csv("A14;Traktor;abc")
