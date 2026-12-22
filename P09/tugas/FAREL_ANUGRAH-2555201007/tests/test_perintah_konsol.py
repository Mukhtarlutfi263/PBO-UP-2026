
"""Pengujian interpreter perintah konsol."""

from src.model.pegawai import Pegawai, PegawaiHarian, PegawaiTetap
from src.model.penyusun_laporan import PenyusunLaporan
from src.ui.perintah_konsol import PerintahKonsol


def buat_konsol() -> PerintahKonsol:
    """Membuat konsol dengan data pegawai contoh."""
    pegawai = [
        PegawaiTetap("P001", "Andi", 2_000_000, 200_000),
        PegawaiHarian("P002", "Budi", 25_000, 160),
        Pegawai("P003", "Citra", 1_500_000),
    ]
    laporan = PenyusunLaporan(pegawai)
    return PerintahKonsol(laporan)

def test_perintah_bantuan() -> None:
    konsol = buat_konsol()

    hasil = konsol.jalankan("bantuan")

    assert "rekap" in hasil
    assert "tertinggi" in hasil
    assert "total" in hasil

def test_perintah_tanda_tanya() -> None:
    konsol = buat_konsol()

    assert konsol.jalankan("?") == konsol.jalankan("bantuan")

def test_perintah_kosong() -> None:
    konsol = buat_konsol()

    assert konsol.jalankan("") == "Perintah tidak boleh kosong."

def test_perintah_hanya_spasi() -> None:
    konsol = buat_konsol()

    assert konsol.jalankan("   ") == "Perintah tidak boleh kosong."

def test_perintah_rekap() -> None:
    konsol = buat_konsol()

    hasil = konsol.jalankan("rekap")

    assert "Andi" in hasil
    assert "Budi" in hasil
    assert "Citra" in hasil

def test_perintah_rekap_dengan_hari() -> None:
    konsol = buat_konsol()

    hasil = konsol.jalankan("rekap 11")

    assert "1100000" in hasil
    assert "2000000" in hasil

def test_perintah_tertinggi() -> None:
    konsol = buat_konsol()

    hasil = konsol.jalankan("tertinggi")

    assert "Budi" in hasil

def test_perintah_tertinggi_dengan_hari() -> None:
    konsol = buat_konsol()

    hasil = konsol.jalankan("tertinggi 11")

    assert "Budi" in hasil

def test_perintah_terendah() -> None:
    konsol = buat_konsol()

    hasil = konsol.jalankan("terendah")

    assert "Citra" in hasil

def test_perintah_terendah_dengan_hari() -> None:
    konsol = buat_konsol()

    hasil = konsol.jalankan("terendah 11")

    assert "Citra" in hasil

def test_perintah_total() -> None:
    konsol = buat_konsol()

    hasil = konsol.jalankan("total")

    assert hasil == "7700000"

def test_perintah_total_dengan_hari() -> None:
    konsol = buat_konsol()

    hasil = konsol.jalankan("total 11")

    assert hasil == "3850000"

def test_perintah_tidak_dikenal() -> None:
    konsol = buat_konsol()

    assert konsol.jalankan("hapus") == "Perintah tidak dikenal: hapus"

def test_perintah_dengan_format_hari_salah() -> None:
    konsol = buat_konsol()

    assert konsol.jalankan("rekap abc") == "Perintah tidak dikenal: rekap"

def test_perintah_dengan_argumen_berlebih() -> None:
    konsol = buat_konsol()

    assert konsol.jalankan("total 11 tambahan") == (
        "Perintah tidak dikenal: total"
    )
