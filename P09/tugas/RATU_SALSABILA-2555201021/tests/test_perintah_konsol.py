"""Pengujian interpreter perintah konsol."""

from src.model.daftar_harga import DaftarHarga
from src.model.traktor import Traktor
from src.ui.perintah_konsol import PerintahKonsol


def buat_perintah() -> PerintahKonsol:
    alat: list[Traktor] = [
        Traktor("TR-01", "Traktor Roda Dua", 150_000, 8),
    ]
    return PerintahKonsol(DaftarHarga(alat))


def test_perintah_kosong() -> None:
    assert "Perintah kosong" in buat_perintah().jalankan("")


def test_perintah_bantuan() -> None:
    assert "Daftar perintah" in buat_perintah().jalankan("bantuan")


def test_perintah_tanda_tanya() -> None:
    assert "Daftar perintah" in buat_perintah().jalankan("?")


def test_perintah_daftar() -> None:
    hasil = buat_perintah().jalankan("daftar 1")
    assert "TR-01" in hasil
    assert "Traktor Roda Dua" in hasil


def test_perintah_harga() -> None:
    hasil = buat_perintah().jalankan("harga TR-01 1")
    assert "Traktor Roda Dua" in hasil
    assert "TR-01" in hasil


def test_perintah_harga_kode_kecil() -> None:
    assert "Traktor Roda Dua" in buat_perintah().jalankan("harga tr-01 1")


def test_perintah_kode_tidak_ditemukan() -> None:
    assert "tidak ditemukan" in buat_perintah().jalankan("harga XX-99 1")


def test_perintah_termurah() -> None:
    assert "Traktor Roda Dua" in buat_perintah().jalankan("termurah 1")


def test_perintah_tidak_dikenal() -> None:
    assert "tidak dikenal" in buat_perintah().jalankan("hapus")


def test_perintah_daftar_hari_bukan_angka() -> None:
    assert "tidak dikenal" in buat_perintah().jalankan("daftar besok")


def test_perintah_harga_tanpa_kode() -> None:
    assert "tidak dikenal" in buat_perintah().jalankan("harga")


def test_perintah_dengan_spasi() -> None:
    assert "Daftar perintah" in buat_perintah().jalankan("  bantuan  ")