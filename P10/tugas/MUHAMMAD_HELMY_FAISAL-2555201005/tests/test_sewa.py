"""Pengujian untuk kelas Sewa dan BarisSewa."""

import pytest

from src.model.alamat import Alamat
from src.model.baris_sewa import BarisSewa
from src.model.galat import (
    AlatSudahAdaDalamSewa,
    BatasAlatTerlampaui,
    DataTidakValid,
    HariTidakValid,
)
from src.model.penyewa import Penyewa
from src.model.pompa_air import PompaAir
from src.model.sewa import Sewa
from src.model.traktor import Traktor


def _buat_penyewa() -> Penyewa:
    """Membuat objek penyewa contoh untuk pengujian."""
    alamat = Alamat("Suka Maju", "Salo", "Bangkinang")
    return Penyewa("1401010101010001", "Budi", alamat, "081234567890")


def test_buat_sewa_baru_kosong() -> None:
    """Transaksi baru dimulai dengan nol alat dan total nol."""
    sewa = Sewa("SW-01", _buat_penyewa())

    assert sewa.jumlah_alat() == 0
    assert sewa.total() == 0
    assert sewa.baris == ()


def test_nomor_sewa_kosong_ditolak() -> None:
    """Nomor sewa kosong harus ditolak."""
    with pytest.raises(DataTidakValid):
        Sewa("   ", _buat_penyewa())


def test_tambah_alat_dan_hitung_total() -> None:
    """Menambahkan beberapa alat menjumlahkan subtotal seluruh baris."""
    sewa = Sewa("SW-01", _buat_penyewa())
    sewa.tambah_alat(Traktor("TR-01", "Traktor", 150_000, 8), 2)
    sewa.tambah_alat(PompaAir("PA-01", "Pompa Air", 75_000, 600), 3)

    assert sewa.jumlah_alat() == 2
    assert sewa.total() == (150_000 * 2) + (75_000 * 3)


def test_salinan_tidak_ikut_berubah_saat_tarif_alat_naik() -> None:
    """Tarif pada baris sewa tidak berubah meski tarif alat diperbarui."""
    traktor = Traktor("TR-01", "Traktor", 150_000, 8)
    baris = BarisSewa(traktor, 2)
    traktor.tarif_harian = 200_000

    assert baris.tarif_saat_sewa == 150_000
    assert baris.subtotal() == 300_000


def test_baris_sewa_hari_nol_ditolak() -> None:
    """Jumlah hari <= 0 pada BarisSewa harus ditolak."""
    traktor = Traktor("TR-01", "Traktor", 150_000, 8)
    with pytest.raises(HariTidakValid):
        BarisSewa(traktor, 0)


def test_alat_sama_tidak_boleh_dua_kali() -> None:
    """Alat dengan kode yang sama ditolak dengan AlatSudahAdaDalamSewa."""
    sewa = Sewa("SW-01", _buat_penyewa())
    sewa.tambah_alat(Traktor("TR-01", "Traktor", 150_000, 8), 2)

    with pytest.raises(AlatSudahAdaDalamSewa):
        sewa.tambah_alat(Traktor("TR-01", "Traktor Duplikat", 160_000, 9), 1)


def test_batas_alat_per_transaksi() -> None:
    """Penambahan alat ke-11 ditolak dengan BatasAlatTerlampaui."""
    sewa = Sewa("SW-01", _buat_penyewa())
    for i in range(1, 11):
        sewa.tambah_alat(Traktor(f"TR-{i:02d}", f"Traktor {i}", 150_000, 8), 1)

    with pytest.raises(BatasAlatTerlampaui):
        sewa.tambah_alat(Traktor("TR-11", "Traktor 11", 150_000, 8), 1)


def test_nota_memuat_nomor_penyewa_dan_total() -> None:
    """Nota menampilkan nomor transaksi, identitas penyewa, dan total."""
    sewa = Sewa("SW-01", _buat_penyewa())
    sewa.tambah_alat(Traktor("TR-01", "Traktor", 150_000, 2), 2)
    teks_nota = sewa.nota()

    assert "NOTA SEWA SW-01" in teks_nota
    assert "Budi" in teks_nota
    assert "TOTAL" in teks_nota
    assert "Rp300.000" in teks_nota