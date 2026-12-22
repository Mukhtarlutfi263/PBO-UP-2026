"""Pengujian kontrak Protocol Sewaan."""

from src.model.alat_tani import AlatTani
from src.model.daftar_harga import DaftarHarga
from src.model.gerobak_dorong import GerobakDorong
from src.model.sewaan import Sewaan


def test_gerobak_memenuhi_kontrak_sewaan() -> None:
    gerobak = GerobakDorong("GD-01", "Gerobak Dorong", 20_000)

    assert isinstance(gerobak, Sewaan)
    assert not isinstance(gerobak, AlatTani)


def test_gerobak_dapat_dimasukkan_ke_daftar_harga() -> None:
    gerobak = GerobakDorong("GD-01", "Gerobak Dorong", 20_000)
    daftar = DaftarHarga([gerobak])

    assert daftar.jumlah_alat == 1
    assert daftar.total_bila_semua_disewa(2) == 40_000


def test_gerobak_menghitung_biaya_sewa() -> None:
    gerobak = GerobakDorong("GD-01", "Gerobak Dorong", 20_000)

    assert gerobak.biaya_sewa(3) == 60_000
    assert gerobak.keterangan() == "GD-01 - Gerobak Dorong"