
"""Pengujian perintah konsol."""

from src.ui.perintah_konsol import jalankan_perintah


def test_perintah_daftar() -> None:
    assert jalankan_perintah("daftar") == "Menampilkan daftar alat."


def test_perintah_total() -> None:
    assert jalankan_perintah("total") == "Menampilkan total biaya."


def test_perintah_keluar() -> None:
    assert jalankan_perintah("keluar") == "Program selesai."


def test_perintah_tidak_dikenal() -> None:
    assert jalankan_perintah("xyz") == "Perintah tidak dikenal."


def test_perintah_tidak_peduli_huruf() -> None:
    assert jalankan_perintah(" DAFTAR ") == "Menampilkan daftar alat."


def test_perintah_kosong() -> None:
    assert jalankan_perintah("") == "Perintah tidak dikenal."


def test_perintah_spasi_saja() -> None:
    assert jalankan_perintah("   ") == "Perintah tidak dikenal."


def test_perintah_total_huruf_besar() -> None:
    assert jalankan_perintah("TOTAL") == "Menampilkan total biaya."


def test_perintah_keluar_dengan_spasi() -> None:
    assert jalankan_perintah(" keluar ") == "Program selesai."
