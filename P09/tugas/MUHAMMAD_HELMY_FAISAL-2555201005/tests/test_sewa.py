"""Pengujian untuk kelas transaksi Sewa."""

import pytest

from src.model.alamat import Alamat
from src.model.baris_sewa import BarisSewa
from src.model.penyewa import Penyewa
from src.model.sewa import Sewa
from src.model.status_sewa import StatusSewa
from src.model.traktor import Traktor


def buat_penyewa() -> Penyewa:
    """Membuat objek penyewa contoh untuk pengujian."""
    alamat_budi = Alamat("Pulau Jambu", "Kuok", "Kuok")
    return Penyewa("1406012709900001", "Budi Santoso", alamat_budi)


def test_salinan_tidak_ikut_berubah_saat_tarif_alat_naik() -> None:
    """Tarif pada baris sewa terkunci saat transaksi dibuat."""
    alat = Traktor("TR-01", "Traktor", 150_000, 8)
    baris = BarisSewa(alat, 3)
    alat.tarif_harian = 175_000
    assert baris.tarif_saat_sewa == 150_000
    assert baris.subtotal() == 450_000


def test_komposisi_tidak_dapat_dibongkar_dari_luar() -> None:
    """Daftar baris dikembalikan sebagai tuple agar tidak bisa dimodifikasi."""
    sewa = Sewa("SW-001", buat_penyewa())
    sewa.tambah_alat(Traktor("TR-01", "Traktor", 150_000, 8), 3)
    with pytest.raises(AttributeError):
        sewa.baris.append(None)  # type: ignore[attr-defined]
    assert sewa.jumlah_alat() == 1


def test_penyewa_tetap_hidup_setelah_sewa_dihapus() -> None:
    """Relasi asosiasi menjaga objek penyewa tetap ada saat sewa dihapus."""
    budi = buat_penyewa()
    sewa = Sewa("SW-001", budi)
    del sewa
    assert budi._nama == "Budi Santoso"


def test_transaksi_selesai_menolak_penambahan_alat() -> None:
    """Transaksi berstatus SELESAI tidak boleh ditambah alat lagi."""
    sewa = Sewa("SW-002", buat_penyewa())
    assert sewa.status == StatusSewa.DIPESAN

    sewa.ubah_status(StatusSewa.SELESAI)
    with pytest.raises(ValueError):
        sewa.tambah_alat(Traktor("TR-01", "Traktor", 150_000, 8), 2)


def test_transaksi_batal_menolak_penambahan_alat() -> None:
    """Transaksi berstatus BATAL tidak boleh ditambah alat lagi."""
    sewa = Sewa("SW-003", buat_penyewa())
    sewa.ubah_status(StatusSewa.BATAL)

    with pytest.raises(ValueError):
        sewa.tambah_alat(Traktor("TR-01", "Traktor", 150_000, 8), 1)