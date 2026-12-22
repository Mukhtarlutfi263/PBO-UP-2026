"""Pengujian Tugas 4 Individu: Hierarki Eksepsi dan Penanganan Kegagalan Kios."""

import pytest

from src.model.galat_kios import (
    AturanKiosDilanggar,
    BarisKiosRusak,
    BatasKatalogTerlampaui,
    DataKiosTidakValid,
    HargaModalTidakValid,
    KiosError,
    KodeProdukTidakValid,
    NamaProdukTidakValid,
    ProdukTerkunci,
    StokTidakCukup,
)
from src.model.kios import Kios, terjemahkan_galat_kios


def test_kios_dapat_dibuat_dan_ambil_data() -> None:
    kios = Kios("GUL", "Gula Pasir", 14000)
    assert kios.kode == "GUL"
    assert kios.nama == "Gula Pasir"
    assert kios.modal == 14000


def test_hitung_harga_jual_memakai_persen_laba() -> None:
    kios = Kios("MYK", "Minyak Goreng", 20000)
    assert kios.hitung_harga_jual() == 23000


def test_daftar_tampil_memakai_f_string_rapi() -> None:
    kios = Kios("BRS", "Beras Solok", 15000)
    hasil = kios.daftar_tampil()
    assert "[BRS  ]" in hasil
    assert "Beras Solok    " in hasil


def test_static_method_harga_masuk_akal() -> None:
    assert Kios.harga_masuk_akal(25000) is True
    assert Kios.harga_masuk_akal(-1000) is False
    assert Kios.harga_masuk_akal(2_000_000) is False


def test_class_method_dari_baris_pendataan() -> None:
    baris = "TLR;Telur Ayam;2000"
    kios = Kios.dari_baris_pendataan(baris)
    assert kios.kode == "TLR"
    assert kios.nama == "Telur Ayam"
    assert kios.modal == 2000


def test_pencacah_bertambah_dengan_pola_selisih() -> None:
    awal = Kios.total_produk_terdaftar()
    _ = Kios("A01", "Beras A", 10000)
    _ = Kios("A02", "Beras B", 12000)
    assert Kios.total_produk_terdaftar() == awal + 2


def test_hierarki_cabang_data_mewarisi_value_error_dan_aturan_tidak() -> None:
    assert issubclass(DataKiosTidakValid, KiosError)
    assert issubclass(DataKiosTidakValid, ValueError)
    assert issubclass(AturanKiosDilanggar, KiosError)
    assert not issubclass(AturanKiosDilanggar, ValueError)


def test_tolak_kode_kosong_dengan_kode_produk_tidak_valid() -> None:
    with pytest.raises(KodeProdukTidakValid):
        Kios("   ", "Beras", 10000)


def test_tolak_nama_kosong_dengan_nama_produk_tidak_valid() -> None:
    with pytest.raises(NamaProdukTidakValid):
        Kios("BRS", "   ", 10000)


def test_tolak_modal_nol_atau_minus_dengan_harga_modal_tidak_valid() -> None:
    with pytest.raises(HargaModalTidakValid):
        Kios("BRS", "Beras", -5000)


def test_tolak_modal_melewati_batas_dengan_harga_modal_tidak_valid() -> None:
    with pytest.raises(HargaModalTidakValid):
        Kios("BRS", "Beras", 2_000_000)


def test_tolak_baris_pendataan_kurang_bagian_dengan_baris_kios_rusak() -> None:
    with pytest.raises(BarisKiosRusak):
        Kios.dari_baris_pendataan("BRS;Beras Solok")


def test_tolak_stok_tidak_cukup_dengan_aturan_kios_dilanggar() -> None:
    kios = Kios("GUL", "Gula Pasir", 14000, stok=5)
    with pytest.raises(StokTidakCukup):
        kios.kurangi_stok(8)


def test_tolak_ubah_produk_nonaktif_dengan_produk_terkunci() -> None:
    kios = Kios("GUL", "Gula Pasir", 14000, stok=5)
    kios.nonaktifkan()
    with pytest.raises(ProdukTerkunci):
        kios.modal = 15000
    with pytest.raises(ProdukTerkunci):
        kios.tambah_stok(3)


def test_baca_rupiah_berhasil() -> None:
    assert Kios.baca_rupiah("15.000") == 15000
    assert Kios.baca_rupiah("Rp 250.000") == 250000


def test_baca_rupiah_gagal_menyimpan_penyebab_aslinya() -> None:
    with pytest.raises(HargaModalTidakValid) as info:
        Kios.baca_rupiah("Lima Belas Ribu")
    assert isinstance(info.value.__cause__, ValueError)


def test_context_manager_pembaruan_paket_berhasil() -> None:
    kios = Kios("MYK", "Minyak Goreng", 20000, stok=10)
    with kios.pembaruan_paket() as k:
        k.modal = 22000
        k.tambah_stok(5)
        k.kurangi_stok(3)
    assert kios.modal == 22000
    assert kios.stok == 12


def test_context_manager_pembaruan_paket_batal_menyeluruh_saat_gagal() -> None:
    kios = Kios("MYK", "Minyak Goreng", 20000, stok=10)
    with pytest.raises(StokTidakCukup):
        with kios.pembaruan_paket() as k:
            k.modal = 25000
            k.tambah_stok(5)
            k.kurangi_stok(50)  # gagal di tengah jalan
    assert kios.modal == 20000
    assert kios.stok == 10


def test_penerjemah_pesan_membedakan_cabang_khusus_dan_umum() -> None:
    assert "Harga modal" in terjemahkan_galat_kios(HargaModalTidakValid("salah"))
    assert "stok barang" in terjemahkan_galat_kios(StokTidakCukup("kurang"))
    assert "dinonaktifkan" in terjemahkan_galat_kios(ProdukTerkunci("terkunci"))
    assert "katalog" in terjemahkan_galat_kios(BatasKatalogTerlampaui("penuh"))
    assert "Data masukan" in terjemahkan_galat_kios(DataKiosTidakValid("umum data"))