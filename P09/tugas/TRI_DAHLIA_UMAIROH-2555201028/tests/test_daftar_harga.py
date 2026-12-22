import pytest

from src.model.alat_tani import AlatTani
from src.model.traktor import Traktor
from src.model.pompa_air import PompaAir
from src.model.perontok import Perontok
from src.model.daftar_harga import DaftarHarga


@pytest.fixture
def daftar() -> DaftarHarga:
    alat: list[AlatTani] = [
        Traktor("TR-01", "Traktor", 150_000, 8),
        PompaAir("PA-01", "Pompa Air", 75_000, 600),
        Perontok("PR-01", "Perontok", 200_000, 900),
    ]
    return DaftarHarga(alat)


def test_daftar_harga_menolak_daftar_kosong() -> None:
    with pytest.raises(ValueError):
        DaftarHarga([])


def test_biaya_semua_satu_hari(daftar: DaftarHarga) -> None:
    assert daftar.biaya_semua(1) == [
        ("Traktor", 250_000),
        ("Pompa Air", 201_000),
        ("Perontok", 400_000),
    ]


def test_biaya_semua_tiga_hari(daftar: DaftarHarga) -> None:
    assert daftar.biaya_semua(3) == [
        ("Traktor", 750_000),
        ("Pompa Air", 603_000),
        ("Perontok", 600_000),
    ]


def test_termurah(daftar: DaftarHarga) -> None:
    assert daftar.termurah(1).kode == "PA-01"


def test_total_bila_semua_disewa(daftar: DaftarHarga) -> None:
    assert daftar.total_bila_semua_disewa(1) == 851_000


def test_daftar_harga_menyalin_daftar_alat() -> None:
    alat: list[AlatTani] = [
        Traktor("TR-02", "Traktor", 150_000, 8)
    ]
    daftar = DaftarHarga(alat)
    alat.clear()

    assert daftar.biaya_semua(1) == [("Traktor", 250_000)]