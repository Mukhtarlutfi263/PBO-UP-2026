
"""Pengujian DaftarHarga."""

import pytest
from src.model.daftar_harga import DaftarHarga
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.sewaan import Sewaan
from src.model.traktor import Traktor


@pytest.fixture
def daftar() -> DaftarHarga:
    """Menyediakan daftar tiga alat tani."""
    return DaftarHarga(
        [
            Traktor("T01", "Traktor", 150_000, 20),
            PompaAir("P01", "Pompa Air", 75_000, 100),
            Perontok("R01", "Mesin Perontok", 200_000),
        ]
    )


def test_biaya_semua(daftar: DaftarHarga) -> None:
    """Biaya setiap alat dihitung sesuai jumlah hari."""
    assert daftar.biaya_semua(3) == [
        ("Traktor", 750_000),
        ("Pompa Air", 288_000),
        ("Mesin Perontok", 600_000),
    ]


def test_termurah(daftar: DaftarHarga) -> None:
    """Pompa Air menjadi alat termurah."""
    assert daftar.termurah(3).nama == "Pompa Air"


def test_total_bila_semua_disewa(daftar: DaftarHarga) -> None:
    """Total biaya seluruh alat dihitung dengan benar."""
    assert daftar.total_bila_semua_disewa(3) == 1_638_000


def test_daftar_kosong_ditolak() -> None:
    """Daftar kosong menghasilkan ValueError."""
    with pytest.raises(ValueError):
        DaftarHarga([])


def test_daftar_menyalin_data() -> None:
    """Perubahan daftar asal tidak mengubah daftar internal."""
    data: list[Sewaan] = [
        Traktor("A01", "Alat Uji", 50_000, 20)
    ]
    daftar = DaftarHarga(data)
    data.clear()

    assert daftar.biaya_semua(2) == [("Alat Uji", 300_000)]


def test_alat_jenis_baru_langsung_ikut_terhitung() -> None:
    """Menambah jenis alat tidak menuntut perubahan pada DaftarHarga."""

    class Penggiling(Traktor):
        """Jenis alat keempat untuk pengujian."""

        def biaya_sewa(self, jumlah_hari: int) -> int:
            return super().biaya_sewa(jumlah_hari) + 25_000

    daftar = DaftarHarga(
        [
            Traktor("T01", "Traktor", 150_000, 20),
            PompaAir("P01", "Pompa Air", 75_000, 100),
            Perontok("R01", "Mesin Perontok", 200_000),
            Penggiling("PG-01", "Penggiling", 100_000, 20),
        ]
    )

    assert len(daftar.biaya_semua(1)) == 4


def test_termurah_berubah_untuk_jangka_waktu_berbeda() -> None:
    daftar = DaftarHarga(
        [
            PompaAir("PA-01", "Pompa Air", 75_000, 100),
            Perontok("PR-01", "Perontok", 60_000),
        ]
    )

    assert daftar.termurah(1).kode == "PA-01"
    assert daftar.termurah(3).kode == "PR-01"
