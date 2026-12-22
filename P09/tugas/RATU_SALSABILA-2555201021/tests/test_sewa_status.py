"""Pengujian aturan perubahan status pada transaksi Sewa."""

import pytest

from src.model.alamat import Alamat
from src.model.penyewa import Penyewa
from src.model.sewa import Sewa
from src.model.status_sewa import StatusSewa
from src.model.traktor import Traktor

def buat_sewa() -> Sewa:
    alamat = Alamat("Kumantan", "Kumantan", "Bangkinang")
    penyewa = Penyewa("1234567890123456", "Ratu Salsabila", alamat)
    return Sewa("SW-01", penyewa)

def buat_traktor(kode: str = "TR-01") -> Traktor:
    return Traktor(kode, "Traktor Roda Dua", 150_000, 8)

def test_sewa_bisa_ditambah_saat_dipesan() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_traktor(), 1)
    assert len(sewa.baris) == 1

def test_sewa_bisa_ditambah_saat_berjalan() -> None:
    sewa = buat_sewa()
    sewa.ubah_status(StatusSewa.BERJALAN)
    sewa.tambah_alat(buat_traktor(), 1)
    assert len(sewa.baris) == 1

@pytest.mark.parametrize("status", [StatusSewa.SELESAI, StatusSewa.BATAL])
def test_sewa_tidak_bisa_ditambah_setelah_status_akhir(
    status: StatusSewa,
) -> None:
    sewa = buat_sewa()
    sewa.ubah_status(status)

    with pytest.raises(ValueError):
        sewa.tambah_alat(buat_traktor(), 1)

@pytest.mark.parametrize("status", [StatusSewa.SELESAI, StatusSewa.BATAL])
def test_status_akhir_tidak_bisa_diubah_lagi(status: StatusSewa) -> None:
    sewa = buat_sewa()
    sewa.ubah_status(status)

    with pytest.raises(ValueError):
        sewa.ubah_status(StatusSewa.DIPESAN)