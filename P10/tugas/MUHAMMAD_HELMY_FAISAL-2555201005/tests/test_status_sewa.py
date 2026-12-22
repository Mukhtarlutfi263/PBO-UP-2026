"""Pengujian untuk Enum StatusSewa dan aturan perubahan status di Sewa."""

import pytest

from src.model.alamat import Alamat
from src.model.galat import TransaksiTerkunci
from src.model.penyewa import Penyewa
from src.model.pompa_air import PompaAir
from src.model.sewa import Sewa
from src.model.status_sewa import StatusSewa
from src.model.traktor import Traktor


def _buat_sewa() -> Sewa:
    """Membuat transaksi sewa contoh untuk pengujian status."""
    alamat = Alamat("Suka Maju", "Salo", "Bangkinang")
    penyewa = Penyewa("1401010101010001", "Budi", alamat, "081234567890")
    return Sewa("SW-01", penyewa)


def test_nilai_status_sewa_valid_dan_salah_ketik_ditolak() -> None:
    """Nilai sah diterima Enum dan salah ketik ditolak dengan ValueError."""
    assert StatusSewa("dipesan") is StatusSewa.DIPESAN
    assert StatusSewa("berjalan") is StatusSewa.BERJALAN
    assert StatusSewa("selesai") is StatusSewa.SELESAI
    assert StatusSewa("batal") is StatusSewa.BATAL

    with pytest.raises(ValueError):
        StatusSewa("seleai")


def test_boleh_diubah_sesuai_status() -> None:
    """Hanya DIPESAN dan BERJALAN yang boleh diubah."""
    assert StatusSewa.DIPESAN.boleh_diubah() is True
    assert StatusSewa.BERJALAN.boleh_diubah() is True
    assert StatusSewa.SELESAI.boleh_diubah() is False
    assert StatusSewa.BATAL.boleh_diubah() is False


def test_status_selesai_tidak_boleh_diubah() -> None:
    """Transaksi yang sudah SELESAI menolak perubahan status lagi."""
    sewa = _buat_sewa()
    sewa.ubah_status(StatusSewa.SELESAI)

    with pytest.raises(TransaksiTerkunci):
        sewa.ubah_status(StatusSewa.BERJALAN)


def test_transaksi_selesai_tidak_boleh_ditambah_alat() -> None:
    """Transaksi yang sudah SELESAI menolak penambahan alat."""
    sewa = _buat_sewa()
    sewa.tambah_alat(Traktor("TR-01", "Traktor", 150_000, 8), 2)
    sewa.ubah_status(StatusSewa.SELESAI)

    with pytest.raises(TransaksiTerkunci):
        sewa.tambah_alat(PompaAir("PA-01", "Pompa", 75_000, 600), 1)


def test_transaksi_batal_tidak_boleh_ditambah_alat() -> None:
    """Transaksi yang sudah BATAL menolak penambahan alat."""
    sewa = _buat_sewa()
    sewa.ubah_status(StatusSewa.BATAL)

    with pytest.raises(TransaksiTerkunci):
        sewa.tambah_alat(Traktor("TR-01", "Traktor", 150_000, 8), 1)