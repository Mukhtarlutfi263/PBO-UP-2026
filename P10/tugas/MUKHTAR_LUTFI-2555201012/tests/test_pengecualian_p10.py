
"""Pengujian pengecualian khusus P10."""

import pytest
from src.kios import KatalogProduk, Kios, pesan_untuk_pemilik
from src.pengecualian import (
    AturanUsahaDilanggar,
    DataTidakValid,
    FormatDataProdukRusak,
    HargaTidakValid,
    KodeProdukTidakValid,
    MarginTidakWajar,
    NamaProdukTidakValid,
    ProdukSudahTerdaftar,
    StokTidakValid,
)


def buat_produk() -> Kios:
    return Kios("BRG001", "Beras", 10000, 12000, 20)


def test_cabang_data_mewarisi_value_error() -> None:
    assert issubclass(DataTidakValid, ValueError)


def test_cabang_aturan_usaha_bukan_value_error() -> None:
    assert not issubclass(AturanUsahaDilanggar, ValueError)


def test_kode_kosong_menggunakan_exception_khusus() -> None:
    with pytest.raises(KodeProdukTidakValid):
        Kios("", "Beras", 10000, 12000, 20)


def test_nama_kosong_menggunakan_exception_khusus() -> None:
    with pytest.raises(NamaProdukTidakValid):
        Kios("BRG001", "", 10000, 12000, 20)


def test_harga_nol_menggunakan_exception_khusus() -> None:
    with pytest.raises(HargaTidakValid):
        Kios("BRG001", "Beras", 0, 12000, 20)


def test_stok_negatif_menggunakan_exception_khusus() -> None:
    with pytest.raises(StokTidakValid):
        Kios("BRG001", "Beras", 10000, 12000, -1)


def test_margin_tidak_wajar_menggunakan_exception_khusus() -> None:
    with pytest.raises(MarginTidakWajar):
        Kios("BRG001", "Beras", 10000, 10500, 20)


def test_format_csv_salah_menggunakan_exception_khusus() -> None:
    with pytest.raises(FormatDataProdukRusak):
        Kios.dari_baris_csv("BRG001|Beras|10000")


def test_baca_rupiah_menyimpan_penyebab_error() -> None:
    with pytest.raises(HargaTidakValid) as hasil:
        Kios.baca_rupiah("sepuluh ribu")

    assert isinstance(hasil.value.__cause__, ValueError)


def test_katalog_menolak_kode_produk_duplikat() -> None:
    katalog = KatalogProduk()
    katalog.tambah(buat_produk())

    with pytest.raises(ProdukSudahTerdaftar):
        katalog.tambah(buat_produk())


def test_transaksi_mengembalikan_katalog_saat_gagal() -> None:
    katalog = KatalogProduk()
    produk_awal = buat_produk()
    produk_baru = Kios("BRG002", "Gula", 10000, 12000, 10)
    katalog.tambah(produk_awal)

    with pytest.raises(ProdukSudahTerdaftar), katalog.transaksi():
        katalog.tambah(produk_baru)
        katalog.tambah(produk_awal)

    assert katalog.semua_produk() == [produk_awal]


def test_transaksi_menyimpan_perubahan_saat_berhasil() -> None:
    katalog = KatalogProduk()
    produk = buat_produk()

    with katalog.transaksi():
        katalog.tambah(produk)

    assert katalog.semua_produk() == [produk]


def test_pesan_untuk_pemilik_mengenali_harga() -> None:
    pesan = pesan_untuk_pemilik(HargaTidakValid("Harga salah"))

    assert "harga" in pesan.lower()


def test_pesan_untuk_pemilik_mengenali_produk_duplikat() -> None:
    pesan = pesan_untuk_pemilik(
        ProdukSudahTerdaftar("Kode sudah ada")
    )

    assert "berbeda" in pesan.lower()
