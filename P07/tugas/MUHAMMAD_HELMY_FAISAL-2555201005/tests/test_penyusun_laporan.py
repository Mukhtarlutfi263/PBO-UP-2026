import pytest

from src.format_laporan import format_nilai
from src.model.pegawai import Pegawai
from src.model.pegawai_lapangan import PegawaiLapangan
from src.model.pegawai_magang import PegawaiMagang
from src.model.pegawai_tetap import PegawaiTetap
from src.model.penyusun_laporan import PenyusunLaporan
from src.ui.perintah_pegawai import PerintahPegawai


def daftar_contoh_pegawai() -> list[Pegawai]:
    return [
        PegawaiTetap("19900101", "Budi", 150_000, "III/a"),
        PegawaiLapangan("19900102", "Siti", 120_000, 15),
        PegawaiMagang("M001", "Andi", 80_000, "Universitas Pahlawan"),
    ]

def test_pegawai_jenis_baru_langsung_ikut_terhitung() -> None:
    """Menambah jenis pegawai keempat tidak menuntut perubahan pada PenyusunLaporan."""

    class PegawaiHonorer(Pegawai):
        def hitung_penghasilan(self, jumlah_hari: int) -> int:
            return super().hitung_penghasilan(jumlah_hari) + 100_000

    daftar: list[Pegawai] = [
        *daftar_contoh_pegawai(),
        PegawaiHonorer("H001", "Rina", 90_000),
    ]
    laporan = PenyusunLaporan(daftar)

    assert laporan.jumlah_pegawai == 4
    assert laporan.total_penghasilan(10) == 5_300_000

def test_tolak_daftar_pegawai_kosong() -> None:
    with pytest.raises(ValueError):
        PenyusunLaporan([])


def test_rekap_penghasilan_seluruh_pegawai() -> None:
    laporan = PenyusunLaporan(daftar_contoh_pegawai())
    rekap = laporan.rekap_penghasilan(10)

    assert rekap == [
        ("Budi", 2_000_000),
        ("Siti", 1_500_000),
        ("Andi", 800_000),
    ]


def test_penghasilan_tertinggi() -> None:
    laporan = PenyusunLaporan(daftar_contoh_pegawai())
    assert laporan.tertinggi(10).nip == "19900101"


def test_penghasilan_terendah() -> None:
    laporan = PenyusunLaporan(daftar_contoh_pegawai())
    assert laporan.terendah(10).nip == "M001"


def test_total_penghasilan() -> None:
    laporan = PenyusunLaporan(daftar_contoh_pegawai())
    assert laporan.total_penghasilan(10) == 4_300_000


def test_salinan_daftar_tidak_bocor_saat_list_asal_diubah() -> None:
    sumber = daftar_contoh_pegawai()
    laporan = PenyusunLaporan(sumber)
    sumber.clear()
    assert laporan.jumlah_pegawai == 3

def test_format_nilai_int_rupiah() -> None:
    assert format_nilai(2_000_000) == "Rp2.000.000"


def test_format_nilai_float_persen() -> None:
    assert format_nilai(0.875) == "87.5%"


def test_format_nilai_list_dan_fallback() -> None:
    assert format_nilai([150_000, 300_000]) == "Rp150.000, Rp300.000"
    assert format_nilai("Aktif") == "Aktif"

def test_perintah_bantuan_dan_tanda_tanya() -> None:
    konsol = PerintahPegawai(PenyusunLaporan(daftar_contoh_pegawai()))
    assert "Perintah tersedia:" in konsol.jalankan("bantuan")
    assert "Perintah tersedia:" in konsol.jalankan("?")


def test_perintah_rekap_dan_gaji_nip() -> None:
    konsol = PerintahPegawai(PenyusunLaporan(daftar_contoh_pegawai()))
    hasil_rekap = konsol.jalankan("rekap 10")
    assert "Budi: Rp2.000.000" in hasil_rekap
    assert "Andi: Rp800.000" in hasil_rekap
    assert konsol.jalankan("gaji 19900101 10") == "Budi (10 hari): Rp2.000.000"


def test_perintah_tertinggi_terendah_dan_total() -> None:
    konsol = PerintahPegawai(PenyusunLaporan(daftar_contoh_pegawai()))
    assert "Budi - Rp2.000.000" in konsol.jalankan("tertinggi 10")
    assert "Andi - Rp800.000" in konsol.jalankan("terendah 10")
    assert "Rp4.300.000" in konsol.jalankan("total 10")

def test_tolak_perintah_kosong() -> None:
    konsol = PerintahPegawai(PenyusunLaporan(daftar_contoh_pegawai()))
    assert konsol.jalankan("   ") == "Perintah kosong. Ketik 'bantuan'."


def test_tolak_perintah_asing_satu_kata() -> None:
    konsol = PerintahPegawai(PenyusunLaporan(daftar_contoh_pegawai()))
    assert konsol.jalankan("hapus") == "Perintah 'hapus' tidak dikenal. Ketik 'bantuan'."


def test_tolak_perintah_kelebihan_argumen() -> None:
    konsol = PerintahPegawai(PenyusunLaporan(daftar_contoh_pegawai()))
    assert konsol.jalankan("rekap 10 20 30") == "Perintah 'rekap' tidak dikenal. Ketik 'bantuan'."


def test_tolak_perintah_hari_bukan_angka() -> None:
    konsol = PerintahPegawai(PenyusunLaporan(daftar_contoh_pegawai()))
    assert konsol.jalankan("rekap sepuluh") == "Perintah 'rekap' tidak dikenal. Ketik 'bantuan'."


def test_tolak_perintah_hari_nol_atau_negatif() -> None:
    konsol = PerintahPegawai(PenyusunLaporan(daftar_contoh_pegawai()))
    assert konsol.jalankan("tertinggi 0") == "Perintah 'tertinggi' tidak dikenal. Ketik 'bantuan'."
    assert konsol.jalankan("total -5") == "Perintah 'total' tidak dikenal. Ketik 'bantuan'."


def test_tangani_nip_tidak_ditemukan() -> None:
    konsol = PerintahPegawai(PenyusunLaporan(daftar_contoh_pegawai()))
    assert konsol.jalankan("gaji 99999999 5") == "Pegawai dengan NIP 99999999 tidak ditemukan."