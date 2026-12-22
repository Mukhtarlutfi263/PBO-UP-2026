"""Pengujian Unit untuk Kelas Kios, Hierarki Galat, dan Context Manager."""

import pytest

from src.model.galat_kios import (
    AturanKiosDilanggar,
    BarangDiarsipkan,
    DataKiosTidakValid,
    FormatBarisKiosRusak,
    HargaJualRugi,
    HargaPokokTidakValid,
    JumlahStokTidakValid,
    KodeBarangTidakValid,
    NamaBarangTidakValid,
    StokKiosTidakCukup,
)
from src.model.kios import Kios, terjemahkan_galat_kios


def test_inisialisasi_kios_dan_akses_property() -> None:
    """Memastikan atribut barang kios tersimpan dengan benar."""
    barang = Kios("BRS-01", "Beras Kampar 10kg", 130000)
    assert barang.kode == "BRS-01"
    assert barang.nama == "Beras Kampar 10kg"
    assert barang.harga_pokok == 130000


def test_hitung_harga_jual_dengan_margin_persen() -> None:
    """Modal 50.000 dengan margin 20% menghasilkan harga jual 60.000."""
    barang = Kios("MYK-01", "Minyak Kita", 50000)
    assert barang.hitung_harga_jual() == 60000


def test_format_baris_tabel_fstring_alignment() -> None:
    """Memastikan format baris tabel memuat kode dan nama barang."""
    barang = Kios("GLA-01", "Gula Aren Lokal", 18000)
    hasil = barang.format_baris_tabel()
    assert "[GLA-01]" in hasil
    assert "Gula Aren Lokal" in hasil


def test_static_method_cek_harga_valid() -> None:
    """Memastikan pemeriksaan kewajaran harga berjalan sesuai batas."""
    assert Kios.cek_harga_valid(50000) is True
    assert Kios.cek_harga_valid(0) is False
    assert Kios.cek_harga_valid(-10000) is False
    assert Kios.cek_harga_valid(3_000_000) is False


def test_classmethod_dari_teks_pembatas_berhasil() -> None:
    """Memastikan parsing baris teks valid menghasilkan objek Kios."""
    baris = "TLR-01|Telur Ayam Kampung|25000"
    barang = Kios.dari_teks_pembatas(baris)
    assert barang.kode == "TLR-01"
    assert barang.nama == "Telur Ayam Kampung"
    assert barang.harga_pokok == 25000


def test_pencacah_produk_bertambah_dengan_pola_selisih() -> None:
    """Mengecek pencacah produk bertambah saat objek baru dibuat."""
    awal = Kios.jumlah_terdaftar()
    _ = Kios("X-01", "Produk Uji A", 15000)
    _ = Kios("X-02", "Produk Uji B", 25000)
    assert Kios.jumlah_terdaftar() == awal + 2


def test_tolak_kode_spasi_kosong() -> None:
    """Kode kosong ditolak dengan KodeBarangTidakValid."""
    with pytest.raises(KodeBarangTidakValid):
        Kios("   ", "Beras Pulut", 20000)


def test_tolak_nama_spasi_kosong() -> None:
    """Nama kosong ditolak dengan NamaBarangTidakValid."""
    with pytest.raises(NamaBarangTidakValid):
        Kios("BRS-02", "   ", 20000)


def test_tolak_harga_pokok_nol_atau_minus() -> None:
    """Harga pokok nol atau minus ditolak dengan HargaPokokTidakValid."""
    with pytest.raises(HargaPokokTidakValid):
        Kios("BRS-03", "Beras Anak Daro", 0)


def test_tolak_harga_pokok_melebihi_maksimum() -> None:
    """Harga pokok melebihi batas ditolak dengan HargaPokokTidakValid."""
    with pytest.raises(HargaPokokTidakValid):
        Kios("BRS-04", "Beras Premium", 3_000_000)


def test_tolak_format_teks_pembatas_kurang_bagian() -> None:
    """Baris teks kurang bagian ditolak dengan FormatBarisKiosRusak."""
    with pytest.raises(FormatBarisKiosRusak):
        Kios.dari_teks_pembatas("BRS-05|Beras Solok")


def test_tolak_format_teks_pembatas_harga_bukan_digit() -> None:
    """Harga bukan angka ditolak dengan HargaPokokTidakValid dan menyimpan __cause__."""
    with pytest.raises(HargaPokokTidakValid) as info:
        Kios.dari_teks_pembatas("BRS-06|Beras Solok|Seratus Ribu")
    assert isinstance(info.value.__cause__, ValueError)


def test_baca_rupiah_gagal_menyimpan_penyebab_aslinya() -> None:
    """Method baca_rupiah menyimpan ValueError asli pada __cause__."""
    assert Kios.baca_rupiah("Rp 125.000") == 125000
    with pytest.raises(HargaPokokTidakValid) as info:
        Kios.baca_rupiah("dua puluh ribu")
    assert isinstance(info.value.__cause__, ValueError)


def test_tolak_penambahan_stok_nol_atau_minus() -> None:
    """Penambahan stok <= 0 ditolak dengan JumlahStokTidakValid."""
    barang = Kios("PPK-01", "Pupuk Urea", 120_000, stok=10)
    with pytest.raises(JumlahStokTidakValid):
        barang.tambah_stok(0)


def test_tolak_penjualan_melebihi_stok() -> None:
    """Pengurangan stok melebihi sisa ditolak dengan StokKiosTidakCukup."""
    barang = Kios("PPK-02", "Pupuk NPK", 150_000, stok=5)
    with pytest.raises(StokKiosTidakCukup):
        barang.kurangi_stok(8)


def test_tolak_harga_promo_lebih_rendah_dari_modal() -> None:
    """Harga promo di bawah harga pokok ditolak dengan HargaJualRugi."""
    barang = Kios("BBN-01", "Bibit Jagung", 80_000)
    with pytest.raises(HargaJualRugi):
        barang.validasi_harga_promo(70_000)


def test_tolak_ubah_barang_yang_sudah_diarsipkan() -> None:
    """Barang yang sudah diarsipkan menolak perubahan harga dan stok."""
    barang = Kios("OBT-01", "Herbisida", 65_000, stok=12)
    barang.arsipkan()
    with pytest.raises(BarangDiarsipkan):
        barang.harga_pokok = 70_000
    with pytest.raises(BarangDiarsipkan):
        barang.tambah_stok(5)


def test_sesi_pembaruan_gagal_dibatalkan_seluruhnya() -> None:
    """Context manager mengembalikan stok dan harga semula bila gagal di tengah jalan."""
    barang = Kios("BRS-10", "Beras Organik", 100_000, stok=10)
    with pytest.raises(StokKiosTidakCukup):
        with barang.sesi_pembaruan() as item:
            item.tambah_stok(5)
            item.harga_pokok = 110_000
            item.kurangi_stok(50)

    assert barang.stok == 10
    assert barang.harga_pokok == 100_000


def test_pewarisan_cabang_dan_penerjemah_pesan() -> None:
    """Memastikan pemisahan cabang ValueError dan hasil terjemahan pesan."""
    assert issubclass(DataKiosTidakValid, ValueError)
    assert not issubclass(AturanKiosDilanggar, ValueError)

    pesan_data = terjemahkan_galat_kios(HargaPokokTidakValid("salah"))
    pesan_aturan = terjemahkan_galat_kios(StokKiosTidakCukup("kurang"))

    assert "Harga tidak valid" in pesan_data
    assert "stok barang di kios tidak mencukupi" in pesan_aturan