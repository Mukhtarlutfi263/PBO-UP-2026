"""Pengujian enkapsulasi untuk kelas AlatTani."""

import pytest

from src.model.alat_tani import AlatTani
from src.model.traktor import Traktor


def buat_alat() -> Traktor:
    return Traktor("TR-01", "Traktor", 150000, 10)


def test_alat_tani_merupakan_kelas_abstrak() -> None:
    with pytest.raises(TypeError):
        AlatTani("TR-01", "Traktor", 150000)  # type: ignore[abstract]


def test_data_alat_dapat_dibaca() -> None:
    alat = buat_alat()
    assert alat.kode == "TR-01"
    assert alat.nama == "Traktor"


def test_biaya_sewa() -> None:
    alat = buat_alat()
    assert alat.biaya_sewa(3) == 750000


def test_keterangan() -> None:
    alat = buat_alat()
    assert "[TR-01] Traktor" in alat.keterangan()


def test_tarif_bisa_diubah_dengan_nilai_valid() -> None:
    alat = buat_alat()
    alat.tarif_harian = 200000
    assert alat.tarif_harian == 200000


@pytest.mark.parametrize("tarif", [0, -1, 5000001, -100])
def test_tarif_tidak_valid_ditolak(tarif: int) -> None:
    with pytest.raises(ValueError):
        Traktor("TR-01", "Traktor", tarif, 10)


def test_kode_hanya_bisa_dibaca() -> None:
    alat = buat_alat()
    with pytest.raises(AttributeError):
        alat.kode = "TR-02"  # type: ignore[misc]


def test_nama_hanya_bisa_dibaca() -> None:
    alat = buat_alat()
    with pytest.raises(AttributeError):
        alat.nama = "Traktor Baru"  # type: ignore[misc]


def test_tarif_tidak_valid_saat_diubah() -> None:
    alat = buat_alat()
    with pytest.raises(ValueError):
        alat.tarif_harian = 0