
"""Pengujian model BarisSewa dan Sewa."""

import pytest
from src.model.alamat import Alamat
from src.model.alat_tani import AlatTani
from src.model.baris_sewa import BarisSewa
from src.model.penyewa import Penyewa
from src.model.sewa import Sewa
from src.model.status_sewa import StatusSewa


class AlatUji(AlatTani):
    """Implementasi konkret AlatTani khusus untuk pengujian."""

    def biaya_tambahan(self, _jumlah_hari: int) -> int:
        return 0

    def syarat_pemakaian(self) -> str:
        return "Alat untuk keperluan pengujian."


def buat_alat(
    kode: str = "TR-01",
    nama: str = "Traktor",
    tarif: int = 150_000,
) -> AlatUji:
    return AlatUji(kode, nama, tarif)


def buat_penyewa() -> Penyewa:
    alamat = Alamat("Pulau Jambu", "Kuok", "Kuok")
    return Penyewa("1406012509900001", "Budi Santoso", alamat)


def test_baris_sewa_menyimpan_tarif_saat_transaksi() -> None:
    alat = buat_alat()
    baris = BarisSewa(alat, 2)

    alat.tarif_harian = 200_000

    assert baris.tarif_saat_sewa == 150_000
    assert baris.subtotal() == 300_000


def test_baris_sewa_menolak_jumlah_hari_nol() -> None:
    with pytest.raises(ValueError):
        BarisSewa(buat_alat(), 0)


def test_baris_sewa_menolak_jumlah_hari_minus() -> None:
    with pytest.raises(ValueError):
        BarisSewa(buat_alat(), -1)


def test_sewa_menyimpan_penyewa() -> None:
    penyewa = buat_penyewa()
    sewa = Sewa("SW-01", penyewa)

    assert sewa.penyewa is penyewa


def test_sewa_menolak_nomor_kosong() -> None:
    with pytest.raises(ValueError):
        Sewa("   ", buat_penyewa())


def test_sewa_menambahkan_alat() -> None:
    sewa = Sewa("SW-02", buat_penyewa())

    sewa.tambah_alat(buat_alat("TR-04"), 2)

    assert len(sewa.baris) == 1


def test_sewa_menghitung_total() -> None:
    sewa = Sewa("SW-03", buat_penyewa())

    alat1 = buat_alat("TR-05", "Traktor", 150_000)
    alat2 = buat_alat("TR-06", "Pompa", 50_000)

    sewa.tambah_alat(alat1, 2)
    sewa.tambah_alat(alat2, 3)

    assert sewa.total() == 450_000


def test_sewa_menolak_alat_duplikat() -> None:
    sewa = Sewa("SW-04", buat_penyewa())
    alat = buat_alat("TR-07")

    sewa.tambah_alat(alat, 2)

    with pytest.raises(ValueError):
        sewa.tambah_alat(alat, 3)


def test_baris_sewa_tidak_bisa_diubah_dari_luar() -> None:
    sewa = Sewa("SW-05", buat_penyewa())

    sewa.tambah_alat(buat_alat("TR-08"), 2)
    daftar = sewa.baris

    assert isinstance(daftar, tuple)
    assert len(daftar) == 1


def test_sewa_menolak_alat_ke_11() -> None:
    sewa = Sewa("SW-06", buat_penyewa())

    for nomor in range(10):
        alat = buat_alat(
            f"TR-{nomor + 10}",
            f"Alat {nomor}",
            100_000,
        )
        sewa.tambah_alat(alat, 1)

    alat_ke_11 = buat_alat("TR-99", "Alat tambahan", 100_000)

    with pytest.raises(ValueError):
        sewa.tambah_alat(alat_ke_11, 1)


def test_status_awal_sewa_adalah_dipesan() -> None:
    sewa = Sewa("SW-07", buat_penyewa())

    assert sewa.status is StatusSewa.DIPESAN


def test_status_sewa_dapat_diubah() -> None:
    sewa = Sewa("SW-08", buat_penyewa())

    sewa.status = StatusSewa.BERJALAN

    assert sewa.status is StatusSewa.BERJALAN


def test_sewa_menolak_status_bukan_enum() -> None:
    sewa = Sewa("SW-09", buat_penyewa())

    with pytest.raises(TypeError):
        sewa.status = "selesai"  # type: ignore[assignment]


def test_sewa_selesai_menolak_penambahan_alat() -> None:
    sewa = Sewa("SW-10", buat_penyewa())
    sewa.status = StatusSewa.SELESAI

    with pytest.raises(ValueError):
        sewa.tambah_alat(buat_alat(), 1)


def test_sewa_batal_menolak_penambahan_alat() -> None:
    sewa = Sewa("SW-11", buat_penyewa())
    sewa.status = StatusSewa.BATAL

    with pytest.raises(ValueError):
        sewa.tambah_alat(buat_alat(), 1)


def test_sewa_berjalan_masih_boleh_menambah_alat() -> None:
    sewa = Sewa("SW-12", buat_penyewa())
    sewa.status = StatusSewa.BERJALAN

    sewa.tambah_alat(buat_alat(), 1)

    assert sewa.jumlah_alat() == 1
