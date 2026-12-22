import pytest

from src.model.daftar_harga import DaftarHarga
from src.model.traktor import Traktor
from src.model.pompa_air import PompaAir
from src.model.perontok import Perontok
from src.ui.perintah_konsol import PerintahKonsol


@pytest.fixture
def konsol() -> PerintahKonsol:
    alat = [
        Traktor("TR-01", "Traktor Kubota", 150_000, 8),
        PompaAir("PA-01", "Pompa Air", 75_000, 600),
        Perontok("PR-01", "Perontok Padi", 200_000, 900),
    ]
    daftar = DaftarHarga(alat)
    return PerintahKonsol(daftar, alat)


def test_perintah_kosong(konsol: PerintahKonsol) -> None:
    assert "kosong" in konsol.jalankan("")


def test_perintah_spasi(konsol: PerintahKonsol) -> None:
    assert "kosong" in konsol.jalankan("   ")


def test_bantuan(konsol: PerintahKonsol) -> None:
    assert "Perintah tersedia" in konsol.jalankan("bantuan")


def test_bantuan_tanda_tanya(konsol: PerintahKonsol) -> None:
    assert "Perintah tersedia" in konsol.jalankan("?")


def test_daftar_satu_hari(konsol: PerintahKonsol) -> None:
    hasil = konsol.jalankan("daftar 1")
    assert "Traktor Kubota" in hasil
    assert "Pompa Air" in hasil
    assert "Perontok Padi" in hasil


def test_harga_traktor(konsol: PerintahKonsol) -> None:
    hasil = konsol.jalankan("harga TR-01 3")
    assert hasil == "Traktor Kubota, 3 hari: Rp750.000"


def test_harga_kode_tidak_ditemukan(
    konsol: PerintahKonsol,
) -> None:
    assert "tidak ada dalam daftar" in konsol.jalankan(
        "harga XX-99 1"
    )


def test_termurah(konsol: PerintahKonsol) -> None:
    hasil = konsol.jalankan("termurah 3")
    assert hasil == "Termurah untuk 3 hari: Perontok Padi"


@pytest.mark.parametrize(
    "perintah",
    [
        "ngawur",
        "daftar",
        "harga TR-01",
        "termurah",
        "daftar 1 2 3",
        "harga TR-01 abc",
        "daftar 0",
        "termurah -1",
    ],
)
def test_perintah_tidak_valid(
    konsol: PerintahKonsol,
    perintah: str,
) -> None:
    hasil = konsol.jalankan(perintah)
    assert "tidak dikenal" in hasil