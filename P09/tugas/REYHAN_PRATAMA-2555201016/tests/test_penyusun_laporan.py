
import pytest
from src.laporan.penyusun_laporan import PenyusunLaporan
from src.model.pegawai import Pegawai
from src.model.pegawai_harian import PegawaiHarian
from src.model.pegawai_kontrak import PegawaiKontrak
from src.model.pegawai_tetap import PegawaiTetap


def buat_laporan() -> PenyusunLaporan:
    pegawai: list[Pegawai] = [
        PegawaiHarian("Budi", 100_000, 20),
        PegawaiKontrak("Andi", 2_500_000, 500_000),
        PegawaiTetap("Siti", 4_000_000, 750_000),
    ]
    return PenyusunLaporan(pegawai)


def test_rekap_penghasilan() -> None:
    laporan = buat_laporan()
    assert laporan.rekap_penghasilan() == [
        ("Budi", 2_000_000),
        ("Andi", 3_000_000),
        ("Siti", 4_750_000),
    ]


def test_penghasilan_tertinggi() -> None:
    laporan = buat_laporan()
    assert laporan.penghasilan_tertinggi() == ("Siti", 4_750_000)


def test_penghasilan_terendah() -> None:
    laporan = buat_laporan()
    assert laporan.penghasilan_terendah() == ("Budi", 2_000_000)


def test_total_penghasilan() -> None:
    laporan = buat_laporan()
    assert laporan.total_penghasilan() == 9_750_000


def test_pegawai_jenis_baru_tanpa_pewarisan() -> None:
    class PegawaiLepas:
        nama = "Reyhan"

        def hitung_penghasilan(self) -> int:
            return 3_500_000

    laporan = PenyusunLaporan([PegawaiLepas()])
    assert laporan.rekap_penghasilan() == [("Reyhan", 3_500_000)]
    assert laporan.total_penghasilan() == 3_500_000


def test_daftar_kosong_menghasilkan_error() -> None:
    with pytest.raises(ValueError):
        PenyusunLaporan([])


def test_laporan_dengan_satu_pegawai() -> None:
    pegawai: list[Pegawai] = [
        PegawaiHarian("Budi", 100_000, 10)
    ]
    laporan = PenyusunLaporan(pegawai)
    assert laporan.total_penghasilan() == 1_000_000


def test_menerima_tuple_pegawai() -> None:
    pegawai = (
        PegawaiHarian("Budi", 100_000, 10),
        PegawaiTetap("Siti", 3_000_000, 500_000),
    )
    laporan = PenyusunLaporan(pegawai)
    assert laporan.daftar_pegawai == list(pegawai)


def test_daftar_pegawai_merupakan_salinan() -> None:
    laporan = buat_laporan()
    daftar = laporan.daftar_pegawai
    daftar.clear()
    assert len(laporan.daftar_pegawai) == 3


def test_daftar_awal_tidak_berubah() -> None:
    pegawai: list[Pegawai] = [
        PegawaiHarian("Budi", 100_000, 10)
    ]
    laporan = PenyusunLaporan(pegawai)
    pegawai.append(PegawaiTetap("Siti", 3_000_000, 500_000))
    assert len(laporan.daftar_pegawai) == 1


def test_penghasilan_tertinggi_satu_pegawai() -> None:
    laporan = PenyusunLaporan([
        PegawaiHarian("Budi", 100_000, 10)
    ])
    assert laporan.penghasilan_tertinggi() == ("Budi", 1_000_000)


def test_penghasilan_terendah_satu_pegawai() -> None:
    laporan = PenyusunLaporan([
        PegawaiHarian("Budi", 100_000, 10)
    ])
    assert laporan.penghasilan_terendah() == ("Budi", 1_000_000)


def test_daftar_pegawai_tidak_bisa_diubah_dari_luar() -> None:
    laporan = buat_laporan()
    daftar = laporan.daftar_pegawai
    daftar.pop()
    assert len(laporan.daftar_pegawai) == 3
