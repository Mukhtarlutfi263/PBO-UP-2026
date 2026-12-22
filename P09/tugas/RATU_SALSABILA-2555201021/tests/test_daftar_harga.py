"""Pengujian polimorfisme DaftarHarga."""

import pytest

from src.model.daftar_harga import DaftarHarga
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor
from src.model.alat_tani import AlatTani


def buat_daftar() -> DaftarHarga:
    return DaftarHarga([
        Traktor("T01", "Traktor", 200_000, 10),
        PompaAir("P01", "Pompa", 150_000, 100),
        Perontok("R01", "Perontok", 100_000, 50),
    ])


def test_daftar_menolak_list_kosong() -> None:
    with pytest.raises(ValueError):
        DaftarHarga([])


def test_daftar_menyalin_list() -> None:
    alat = [Traktor("A01", "Alat", 50_000, 10)]
    daftar = DaftarHarga(alat)
    alat.clear()

    assert daftar.total_bila_semua_disewa(1) == 150_000


def test_total_biaya_semua_alat() -> None:
    daftar = buat_daftar()
    assert daftar.total_bila_semua_disewa(2) == 1_142_000


def test_biaya_semua_menghasilkan_nama_dan_biaya() -> None:
    daftar = buat_daftar()
    hasil = daftar.biaya_semua(1)

    assert len(hasil) == 3
    assert hasil[0] == ("Traktor", 300_000)


def test_termurah_memilih_biaya_terendah() -> None:
    daftar = buat_daftar()
    assert daftar.termurah(1).nama == "Pompa"


def test_termurah_berubah_sesuai_jumlah_hari() -> None:
    daftar = DaftarHarga([
        PompaAir("A01", "Alat Biasa", 15_000, 1),
        Perontok("R01", "Perontok", 10_000, 50),
    ])

    assert daftar.termurah(1).nama == "Alat Biasa"
    assert daftar.termurah(2).nama == "Perontok"


def test_polimorfisme_menerima_jenis_alat_baru() -> None:
    class Penggiling(AlatTani):
        def biaya_tambahan(self, jumlah_hari: int) -> int:
            return 50_000 * jumlah_hari

        def syarat_pemakaian(self) -> str:
            return "Digunakan oleh petugas."

    daftar = DaftarHarga([
        Penggiling("G01", "Penggiling Gabah", 100_000),
    ])

    assert daftar.total_bila_semua_disewa(1) == 150_000