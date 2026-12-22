"""Pengujian untuk hierarki SipalaError, rantai penyebab, dan context manager."""

import pytest

from src.model.alamat import Alamat
from src.model.alat_tani import AlatTani
from src.model.galat import (
    AlatSudahAdaDalamSewa,
    AturanUsahaDilanggar,
    DataTidakValid,
    TarifTidakValid,
)
from src.model.penyewa import Penyewa
from src.model.pompa_air import PompaAir
from src.model.sewa import Sewa
from src.model.status_sewa import StatusSewa
from src.model.traktor import Traktor


def buat_sewa() -> Sewa:
    """Membuat objek Sewa contoh untuk pengujian."""
    alamat = Alamat("Suka Maju", "Salo", "Bangkinang")
    penyewa = Penyewa("1401010101010001", "Budi", alamat, "081234567890")
    return Sewa("SW-01", penyewa)


def test_dua_cabang_dapat_dipisahkan_saat_ditangkap() -> None:
    """Cabang DataTidakValid dan AturanUsahaDilanggar dapat dibedakan."""
    sewa = buat_sewa()
    sewa.ubah_status(StatusSewa.SELESAI)
    try:
        sewa.tambah_alat(Traktor("TR-01", "Traktor", 150_000, 8), 3)
    except DataTidakValid:
        pytest.fail("seharusnya bukan galat data")
    except AturanUsahaDilanggar as galat:
        assert "tidak dapat ditambah alat" in str(galat)


def test_baca_rupiah_gagal_menyimpan_penyebab_aslinya() -> None:
    """Method baca_rupiah menyimpan ValueError asli di __cause__."""
    with pytest.raises(TarifTidakValid) as info:
        AlatTani.baca_rupiah("seratus lima puluh ribu")
    assert isinstance(info.value.__cause__, ValueError)


def test_transaksi_gagal_dibatalkan_seluruhnya() -> None:
    """Context manager mengembalikan daftar alat bila gagal di tengah jalan."""
    sewa = buat_sewa()
    with pytest.raises(AlatSudahAdaDalamSewa):
        with sewa.transaksi() as t:
            t.tambah_alat(Traktor("TR-01", "Traktor", 150_000, 8), 3)
            t.tambah_alat(PompaAir("PA-01", "Pompa", 75_000, 600), 2)
            t.tambah_alat(Traktor("TR-01", "Traktor lagi", 160_000, 9), 1)
    assert sewa.jumlah_alat() == 0