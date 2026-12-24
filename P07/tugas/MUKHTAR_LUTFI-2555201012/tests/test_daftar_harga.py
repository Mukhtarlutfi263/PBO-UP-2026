"""Pengujian daftar harga polimorfik."""

import pytest
from src.model.alat_tani import AlatTani
from src.model.daftar_harga import DaftarHarga
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor


@pytest.fixture
def contoh_alat() -> list[AlatTani]:
    return [
        Traktor("TR-01", "Traktor", 150_000, 12),
        PompaAir("PA-01", "Pompa Air", 100_000, 100),
        Perontok("PR-01", "Perontok", 120_000, 500),
    ]


def test_daftar_harga_menolak_daftar_kosong() -> None:
    with pytest.raises(ValueError):
        DaftarHarga([])


def test_daftar_harga_menghitung_jumlah_alat(
    contoh_alat: list[AlatTani],
) -> None:
    assert DaftarHarga(contoh_alat).jumlah_alat == 3


def test_daftar_harga_menyalin_daftar_asli(
    contoh_alat: list[AlatTani],
) -> None:
    daftar = DaftarHarga(contoh_alat)
    contoh_alat.clear()
    assert daftar.jumlah_alat == 3


def test_daftar_harga_menghitung_biaya_semua(
    contoh_alat: list[AlatTani],
) -> None:
    daftar = DaftarHarga(contoh_alat)
    assert daftar.biaya_semua(2) == [
        ("Traktor", 500_000),
        ("Pompa Air", 242_000),
        ("Perontok", 240_000),
    ]


def test_daftar_harga_mencari_alat_termurah(
    contoh_alat: list[AlatTani],
) -> None:
    daftar = DaftarHarga(contoh_alat)
    assert daftar.termurah(2).kode == "PR-01"


def test_daftar_harga_menghitung_total(
    contoh_alat: list[AlatTani],
) -> None:
    daftar = DaftarHarga(contoh_alat)
    assert daftar.total_bila_semua_disewa(2) == 982_000


def test_daftar_harga_menghitung_total_tiga_hari(
    contoh_alat: list[AlatTani],
) -> None:
    daftar = DaftarHarga(contoh_alat)
    assert daftar.total_bila_semua_disewa(3) == 1_473_000


def test_daftar_harga_mendukung_alat_tambahan(
    contoh_alat: list[AlatTani],
) -> None:
    class Penggiling(AlatTani):
        def biaya_tambahan(self, jumlah_hari: int) -> int:
            return 25_000 * jumlah_hari

        def syarat_pemakaian(self) -> str:
            return "Gunakan sesuai petunjuk."

    daftar = DaftarHarga([
        *contoh_alat,
        Penggiling("PG-01", "Penggiling", 100_000),
    ])

    assert daftar.jumlah_alat == 4
    assert daftar.biaya_semua(1)[-1] == ("Penggiling", 125_000)


def test_termurah_dapat_berubah_berdasarkan_durasi() -> None:
    alat: list[AlatTani] = [
        Traktor("TR-02", "Traktor", 100_000, 12),
        Perontok("PR-02", "Perontok", 80_000, 500),
    ]
    daftar = DaftarHarga(alat)

    assert daftar.termurah(1).kode == "PR-02"
    assert daftar.termurah(3).kode == "PR-02"


def test_daftar_harga_meneruskan_validasi_jumlah_hari(
    contoh_alat: list[AlatTani],
) -> None:
    daftar = DaftarHarga(contoh_alat)
    with pytest.raises(ValueError):
        daftar.biaya_semua(-1)


def test_daftar_harga_meneruskan_validasi_tipe_hari(
    contoh_alat: list[AlatTani],
) -> None:
    daftar = DaftarHarga(contoh_alat)
    with pytest.raises(TypeError):
        daftar.total_bila_semua_disewa(2.5)  # type: ignore[arg-type]
