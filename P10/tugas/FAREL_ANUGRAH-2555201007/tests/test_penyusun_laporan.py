
"""Pengujian penyusun laporan dengan polimorfisme."""

import pytest
from src.model.pegawai import (
    Pegawai,
    PegawaiHarian,
    PegawaiKontrak,
    PegawaiTetap,
)
from src.model.penyusun_laporan import PenyusunLaporan


def buat_pegawai() -> list[Pegawai]:
    """Membuat contoh beberapa jenis pegawai."""
    return [
        PegawaiTetap("P001", "Andi", 2_200_000, 220_000),
        PegawaiHarian("P002", "Budi", 25_000, 160),
        PegawaiKontrak("P003", "Citra", 2_000_000, 22),
    ]

def test_rekap_penghasilan_semua_pegawai() -> None:
    laporan = PenyusunLaporan(buat_pegawai())

    assert laporan.rekap_penghasilan() == [
        ("Andi", 2_420_000),
        ("Budi", 4_000_000),
        ("Citra", 2_000_000),
    ]

def test_rekap_penghasilan_setengah_bulan() -> None:
    laporan = PenyusunLaporan(buat_pegawai())

    assert laporan.rekap_penghasilan(11) == [
        ("Andi", 1_210_000),
        ("Budi", 2_000_000),
        ("Citra", 1_000_000),
    ]

def test_tertinggi_adalah_pegawai_harian() -> None:
    laporan = PenyusunLaporan(buat_pegawai())

    assert laporan.tertinggi().nama == "Budi"

def test_terendah_adalah_pegawai_kontrak() -> None:
    laporan = PenyusunLaporan(buat_pegawai())

    assert laporan.terendah().nama == "Citra"

def test_total_penghasilan_semua_pegawai() -> None:
    laporan = PenyusunLaporan(buat_pegawai())

    assert laporan.total_penghasilan() == 8_420_000

def test_total_penghasilan_setengah_bulan() -> None:
    laporan = PenyusunLaporan(buat_pegawai())

    assert laporan.total_penghasilan(11) == 4_210_000

def test_daftar_pegawai_kosong_ditolak() -> None:
    with pytest.raises(
        ValueError,
        match="daftar pegawai tidak boleh kosong",
    ):
        PenyusunLaporan([])

def test_laporan_menyimpan_salinan_daftar() -> None:
    pegawai = buat_pegawai()
    laporan = PenyusunLaporan(pegawai)

    pegawai.clear()

    assert len(laporan.rekap_penghasilan()) == 3

def test_tertinggi_berdasarkan_hari_kerja() -> None:
    pegawai = [
        PegawaiTetap("P001", "Andi", 3_000_000, 0),
        PegawaiHarian("P002", "Budi", 25_000, 160),
    ]
    laporan = PenyusunLaporan(pegawai)

    assert laporan.tertinggi(22).nama == "Budi"
    assert laporan.tertinggi(11).nama == "Budi"

def test_terendah_dapat_berupa_pegawai_induk() -> None:
    pegawai = [
        Pegawai("P001", "Andi", 0),
        PegawaiTetap("P002", "Budi", 2_000_000, 100_000),
    ]
    laporan = PenyusunLaporan(pegawai)

    assert laporan.terendah().nama == "Andi"

def test_polimorfisme_menerima_jenis_pegawai_baru() -> None:
    class PegawaiMagang(Pegawai):
        """Jenis pegawai baru khusus untuk pengujian."""

        def hitung_penghasilan(self, hari_kerja: int = 22) -> int:
            if not 0 <= hari_kerja <= 22:
                raise ValueError("Hari kerja harus antara 0 dan 22.")
            return 50_000 * hari_kerja

    pegawai = [
        PegawaiTetap("P001", "Andi", 2_000_000, 0),
        PegawaiMagang("P004", "Dedi", 0),
    ]
    laporan = PenyusunLaporan(pegawai)

    assert laporan.rekap_penghasilan() == [
        ("Andi", 2_000_000),
        ("Dedi", 1_100_000),
    ]
    assert laporan.terendah().nama == "Dedi"
    assert laporan.total_penghasilan() == 3_100_000

def test_rekap_penghasilan_nol_hari() -> None:
    laporan = PenyusunLaporan(buat_pegawai())

    assert laporan.rekap_penghasilan(0) == [
        ("Andi", 0),
        ("Budi", 0),
        ("Citra", 0),
    ]

def test_total_penghasilan_nol_hari() -> None:
    laporan = PenyusunLaporan(buat_pegawai())

    assert laporan.total_penghasilan(0) == 0

def test_tertinggi_satu_pegawai() -> None:
    laporan = PenyusunLaporan(
        [Pegawai("P001", "Andi", 2_200_000)]
    )

    assert laporan.tertinggi().nama == "Andi"

def test_terendah_satu_pegawai() -> None:
    laporan = PenyusunLaporan(
        [Pegawai("P001", "Andi", 2_200_000)]
    )

    assert laporan.terendah().nama == "Andi"
