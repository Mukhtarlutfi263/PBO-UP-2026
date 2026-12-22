import pytest
from src.model.pegawai import Pegawai
from src.model.pegawai_tetap import PegawaiTetap
from src.model.pegawai_lapangan import PegawaiLapangan
from src.model.pegawai_magang import PegawaiMagang


# --- 4 Uji Penolakan (Validasi) ---
def test_tolak_gaji_pokok_minus_pada_turunan() -> None:
    with pytest.raises(ValueError):
        PegawaiTetap("19900101", "Budi", -100_000, "III/a")


def test_tolak_golongan_kosong() -> None:
    with pytest.raises(ValueError):
        PegawaiTetap("19900101", "Budi", 150_000, "")


def test_tolak_jarak_negatif_pegawai_lapangan() -> None:
    with pytest.raises(ValueError):
        PegawaiLapangan("19900102", "Siti", 120_000, -5)


def test_tolak_asal_kampus_kosong_pegawai_magang() -> None:
    with pytest.raises(ValueError):
        PegawaiMagang("M001", "Andi", 80_000, "   ")


# --- 3 Uji Pola Penimpaan Berbeda ---
def test_penghasilan_pegawai_tetap_tambah_tunjangan() -> None:
    p = PegawaiTetap("19900101", "Budi", 150_000, "III/a")
    assert p.hitung_penghasilan(10) == 2_000_000


def test_penghasilan_pegawai_lapangan_sesuai_jarak() -> None:
    p = PegawaiLapangan("19900102", "Siti", 120_000, 15)
    # Dasar: 120.000 * 5 = 600.000 | Transport: 15 * 2.000 * 5 = 150.000
    assert p.hitung_penghasilan(5) == 750_000


def test_penghasilan_pegawai_magang_batas_maksimal_hari() -> None:
    p = PegawaiMagang("M001", "Andi", 80_000, "Universitas Pahlawan")
    # Masuk 25 hari, dibayar maksimal 20 hari -> 20 * 80.000
    assert p.hitung_penghasilan(25) == 1_600_000


# --- 5 Uji Method Khusus (__str__, __repr__, __eq__, __hash__) ---
def test_str_menampilkan_format_manusia() -> None:
    p = PegawaiTetap("19900101", "Budi", 150_000, "III/a")
    assert "[19900101] Budi" in str(p)


def test_repr_menyebut_nama_kelas_turunan() -> None:
    p = PegawaiLapangan("19900102", "Siti", 120_000, 15)
    assert repr(p).startswith("PegawaiLapangan(")


def test_eq_sama_bila_nip_sama() -> None:
    p1 = PegawaiTetap("19900101", "Budi", 150_000, "III/a")
    p2 = PegawaiTetap("19900101", "Budi Santoso", 170_000, "III/b")
    assert p1 == p2


def test_eq_dengan_bukan_pegawai() -> None:
    p = PegawaiTetap("19900101", "Budi", 150_000, "III/a")
    assert p != "19900101"


def test_pegawai_dapat_menjadi_kunci_dict_dan_set() -> None:
    p1 = PegawaiTetap("19900101", "Budi", 150_000, "III/a")
    p2 = PegawaiTetap("19900101", "Budi Baru", 160_000, "III/b")

    absensi = {p1: "Hadir"}
    assert absensi[p2] == "Hadir"
    assert len({p1, p2}) == 1