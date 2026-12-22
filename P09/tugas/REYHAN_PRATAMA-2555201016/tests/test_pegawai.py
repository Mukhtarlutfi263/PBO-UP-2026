
import pytest
from src.model.pegawai import Pegawai
from src.model.pegawai_harian import PegawaiHarian
from src.model.pegawai_kontrak import PegawaiKontrak
from src.model.pegawai_tetap import PegawaiTetap


def test_pegawai_biasa() -> None:
    pegawai = Pegawai("Reyhan", 3000000)
    assert pegawai.hitung_penghasilan() == 3000000


def test_pegawai_harian() -> None:
    pegawai = PegawaiHarian("Budi", 100000, 20)
    assert pegawai.hitung_penghasilan() == 2000000


def test_pegawai_kontrak() -> None:
    pegawai = PegawaiKontrak("Andi", 2500000, 500000)
    assert pegawai.hitung_penghasilan() == 3000000


def test_pegawai_tetap() -> None:
    pegawai = PegawaiTetap("Siti", 4000000, 750000)
    assert pegawai.hitung_penghasilan() == 4750000


def test_nama_pegawai() -> None:
    pegawai = Pegawai("Reyhan", 3000000)
    assert pegawai.nama == "Reyhan"


def test_gaji_pegawai() -> None:
    pegawai = Pegawai("Reyhan", 3000000)
    assert pegawai.gaji == 3000000


def test_pegawai_nama_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        Pegawai("", 3000000)


def test_pegawai_nama_spasi_ditolak() -> None:
    with pytest.raises(ValueError):
        Pegawai("   ", 3000000)


def test_gaji_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        Pegawai("Budi", -1000)


def test_pegawai_harian_nilai_nol() -> None:
    pegawai = PegawaiHarian("Budi", 100000, 0)
    assert pegawai.hitung_penghasilan() == 0


def test_pegawai_harian_jumlah_hari_negatif() -> None:
    with pytest.raises(ValueError):
        PegawaiHarian("Budi", 100000, -1)


def test_pegawai_kontrak_tunjangan_nol() -> None:
    pegawai = PegawaiKontrak("Andi", 2500000, 0)
    assert pegawai.hitung_penghasilan() == 2500000


def test_pegawai_kontrak_tunjangan_negatif() -> None:
    with pytest.raises(ValueError):
        PegawaiKontrak("Andi", 2500000, -1)


def test_pegawai_tetap_tunjangan_nol() -> None:
    pegawai = PegawaiTetap("Siti", 4000000, 0)
    assert pegawai.hitung_penghasilan() == 4000000


def test_pegawai_tetap_tunjangan_negatif() -> None:
    with pytest.raises(ValueError):
        PegawaiTetap("Siti", 4000000, -1)
