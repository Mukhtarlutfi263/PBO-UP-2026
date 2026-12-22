
"""Pengujian untuk pengelolaan daftar harga sewa."""

import pytest
from src.model.alat_tani import AlatTani
from src.model.daftar_harga import DaftarHarga
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor


@pytest.fixture
def daftar_harga() -> DaftarHarga:
    """Menyediakan daftar harga berisi tiga jenis alat pertanian."""
    alat = [
        Traktor("TR-01", "Traktor Kubota", 150_000, 8),
        PompaAir("PA-01", "Pompa Air 3 Inci", 75_000, 600),
        Perontok("PR-01", "Mesin Perontok", 200_000, 900),
    ]

    return DaftarHarga(alat)


def test_daftar_harga_menolak_daftar_kosong() -> None:
    with pytest.raises(ValueError):
        DaftarHarga([])


def test_daftar_harga_menghitung_jumlah_alat(
    daftar_harga: DaftarHarga,
) -> None:
    assert daftar_harga.jumlah_alat == 3


def test_daftar_harga_menghitung_biaya_semua_alat(
    daftar_harga: DaftarHarga,
) -> None:
    hasil = daftar_harga.biaya_semua(1)

    assert hasil == [
        ("Traktor Kubota", 250_000),
        ("Pompa Air 3 Inci", 201_000),
        ("Mesin Perontok", 400_000),
    ]


def test_daftar_harga_mencari_harga_satu_alat(
    daftar_harga: DaftarHarga,
) -> None:
    hasil = daftar_harga.harga_satu_alat("TR-01", 1)

    assert hasil == ("Traktor Kubota", 250_000)


def test_daftar_harga_mengembalikan_none_jika_kode_tidak_ditemukan(
    daftar_harga: DaftarHarga,
) -> None:
    hasil = daftar_harga.harga_satu_alat("XX-99", 1)

    assert hasil is None


def test_daftar_harga_mencari_alat_termurah(
    daftar_harga: DaftarHarga,
) -> None:
    hasil = daftar_harga.termurah(1)

    assert hasil.kode == "PA-01"
    assert hasil.nama == "Pompa Air 3 Inci"


def test_daftar_harga_menghitung_total_semua_alat(
    daftar_harga: DaftarHarga,
) -> None:
    assert daftar_harga.total_bila_semua_disewa(1) == 851_000


def test_daftar_harga_menghasilkan_tabel(
    daftar_harga: DaftarHarga,
) -> None:
    hasil = daftar_harga.tabel(1)

    assert "Daftar harga sewa untuk 1 hari:" in hasil
    assert "Traktor Kubota: Rp250.000" in hasil
    assert "Pompa Air 3 Inci: Rp201.000" in hasil
    assert "Mesin Perontok: Rp400.000" in hasil


def test_daftar_harga_menerima_subkelas_baru() -> None:
    class Penggiling(AlatTani):
        """Jenis alat baru dengan ongkos angkut tambahan."""

        ONGKOS_ANGKUT = 50_000

        def biaya_tambahan(self, _jumlah_hari: int) -> int:
            return 0

        def syarat_pemakaian(self) -> str:
            return "Penggunaan penggiling harus sesuai petunjuk."

        def biaya_sewa(self, jumlah_hari: int) -> int:
            return (
                super().biaya_sewa(jumlah_hari)
                + self.ONGKOS_ANGKUT
            )

    daftar = DaftarHarga([
        Traktor("TR-01", "Traktor Kubota", 150_000, 8),
        Penggiling("PG-01", "Penggiling Gabah", 120_000),
    ])

    hasil = daftar.harga_satu_alat("PG-01", 3)

    assert hasil == ("Penggiling Gabah", 410_000)
