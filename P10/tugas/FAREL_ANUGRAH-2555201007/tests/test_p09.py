"""Pengujian khusus materi P09: ABC, Protocol, dan Enum."""

import pytest
from src.model.alamat import Alamat
from src.model.alat_tani import AlatTani
from src.model.daftar_harga import DaftarHarga
from src.model.galat import TransaksiTerkunci
from src.model.gerobak_dorong import GerobakDorong
from src.model.penyewa import Penyewa
from src.model.sewa import Sewa, StatusSewa
from src.model.traktor import Traktor


def buat_penyewa() -> Penyewa:
    alamat = Alamat("Pongkai", "Kuok", "Kuok")
    return Penyewa("1234567890123456", "Budi", alamat)


def test_alat_tani_merupakan_kelas_abstrak() -> None:
    with pytest.raises(TypeError):
        AlatTani("TR-01", "Traktor", 150_000)  # type: ignore[abstract]


def test_traktor_memenuhi_kontrak_alat_tani() -> None:
    traktor = Traktor("TR-01", "Traktor", 200_000, 50)

    assert traktor.biaya_tambahan(1) == 100_000
    assert traktor.syarat_pemakaian()


def test_gerobak_dorong_tidak_mewarisi_alat_tani() -> None:
    gerobak = GerobakDorong(20_000)

    assert not isinstance(gerobak, AlatTani)


def test_gerobak_dorong_memenuhi_protocol_sewaan() -> None:
    gerobak = GerobakDorong(20_000)
    daftar = DaftarHarga([gerobak])

    assert daftar.biaya_semua(3) == [("Gerobak Dorong", 60_000)]


def test_total_daftar_harga_gerobak() -> None:
    daftar = DaftarHarga([GerobakDorong(20_000)])

    assert daftar.total_bila_semua_disewa(3) == 60_000


def test_status_awal_sewa_dipesan() -> None:
    sewa = Sewa("SW-2026-001", buat_penyewa())

    assert sewa.status is StatusSewa.DIPESAN


def test_status_sewa_yang_boleh_diubah() -> None:
    assert StatusSewa.DIPESAN.boleh_diubah()
    assert StatusSewa.BERJALAN.boleh_diubah()
    assert not StatusSewa.SELESAI.boleh_diubah()
    assert not StatusSewa.BATAL.boleh_diubah()


@pytest.mark.parametrize(
    "status",
    [StatusSewa.SELESAI, StatusSewa.BATAL],
)
def test_tambah_alat_ditolak_pada_status_akhir(
    status: StatusSewa,
) -> None:
    sewa = Sewa("SW-2026-002", buat_penyewa())
    sewa.ubah_status(status)
    traktor = Traktor("TR-02", "Traktor", 200_000, 50)

    with pytest.raises(TransaksiTerkunci):
        sewa.tambah_alat(traktor, 1)


def test_status_enum_tidak_dikenal_ditolak() -> None:
    with pytest.raises(ValueError):
        StatusSewa("seleai")
