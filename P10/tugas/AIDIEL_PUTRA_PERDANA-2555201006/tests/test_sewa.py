import pytest

from src.model.alamat import Alamat
from src.model.baris_sewa import BarisSewa
from src.model.galat import (
    AlatSudahAdaDalamSewa,
    AturanUsahaDilanggar,
    BatasAlatTerlampaui,
    DataTidakValid,
    TransaksiTerkunci,
)
from src.model.penyewa import Penyewa
from src.model.pompa_air import PompaAir
from src.model.sewa import Sewa
from src.model.status_sewa import StatusSewa
from src.model.traktor import Traktor


def buat_penyewa() -> Penyewa:
    alamat_budi = Alamat("Pulau Jambu", "Kuok", "Kuok")
    return Penyewa("1406012709900001", "Budi Santoso", alamat_budi)


def buat_sewa() -> Sewa:
    return Sewa("SW-001", buat_penyewa())


def test_salinan_tidak_ikut_berubah_saat_tarif_alat_naik() -> None:
    alat = Traktor("TR-01", "Traktor", 150_000, 8)
    baris = BarisSewa(alat, 3)
    alat.tarif_harian = 175_000
    assert baris.tarif_saat_sewa == 150_000
    assert baris.subtotal() == 450_000


def test_komposisi_tidak_dapat_dibongkar_dari_luar() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(Traktor("TR-01", "Traktor", 150_000, 8), 3)
    with pytest.raises(AttributeError):
        sewa.baris.append(None)  # type: ignore[attr-defined]
    assert sewa.jumlah_alat() == 1


def test_penyewa_tetap_hidup_setelah_sewa_dihapus() -> None:
    budi = buat_penyewa()
    sewa = Sewa("SW-001", budi)
    del sewa
    assert budi._nama == "Budi Santoso"


def test_alat_sama_tidak_boleh_dua_kali() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(Traktor("TR-01", "Traktor", 150_000, 8), 2)
    with pytest.raises(AlatSudahAdaDalamSewa):
        sewa.tambah_alat(Traktor("TR-01", "Traktor Lain", 160_000, 9), 1)


def test_batas_alat_per_transaksi() -> None:
    sewa = buat_sewa()
    for i in range(Sewa.BATAS_ALAT_PER_SEWA):
        sewa.tambah_alat(Traktor(f"TR-{i:02d}", f"Traktor {i}", 150_000, 8), 1)
    with pytest.raises(BatasAlatTerlampaui):
        sewa.tambah_alat(Traktor("TR-99", "Traktor Kelebihan", 150_000, 8), 1)


def test_status_selesai_tidak_boleh_diubah() -> None:
    sewa = buat_sewa()
    sewa.ubah_status(StatusSewa.SELESAI)
    with pytest.raises(TransaksiTerkunci):
        sewa.ubah_status(StatusSewa.BERJALAN)


def test_transaksi_selesai_tidak_boleh_ditambah_alat() -> None:
    sewa = buat_sewa()
    sewa.ubah_status(StatusSewa.SELESAI)
    with pytest.raises(TransaksiTerkunci):
        sewa.tambah_alat(Traktor("TR-01", "Traktor", 150_000, 8), 2)


def test_dua_cabang_dapat_dipisahkan_saat_ditangkap() -> None:
    sewa = buat_sewa()
    sewa.ubah_status(StatusSewa.SELESAI)
    try:
        sewa.tambah_alat(Traktor("TR-01", "Traktor", 150_000, 8), 3)
    except DataTidakValid:
        pytest.fail("seharusnya bukan galat data")
    except AturanUsahaDilanggar as galat:
        assert "tidak dapat ditambah alat" in str(galat)


def test_transaksi_gagal_dibatalkan_seluruhnya() -> None:
    sewa = buat_sewa()
    with pytest.raises(AlatSudahAdaDalamSewa):
        with sewa.transaksi() as t:
            t.tambah_alat(Traktor("TR-01", "Traktor", 150_000, 8), 3)
            t.tambah_alat(PompaAir("PA-01", "Pompa", 75_000, 600), 2)
            t.tambah_alat(Traktor("TR-01", "Traktor lagi", 160_000, 9), 1)
    assert sewa.jumlah_alat() == 0