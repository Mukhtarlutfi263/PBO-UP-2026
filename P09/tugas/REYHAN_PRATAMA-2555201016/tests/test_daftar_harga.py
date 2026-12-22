import pytest
from src.model.alat_tani import AlatTani
from src.model.daftar_harga import DaftarHarga
from src.model.gerobak_dorong import GerobakDorong
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.sewaan import Sewaan
from src.model.traktor import Traktor


class AlatUji(AlatTani):
    """Kelas konkret untuk pengujian daftar harga."""

    def biaya_tambahan(self, _jumlah_hari: int) -> int:
        return 0

    def syarat_pemakaian(self) -> str:
        return "Tidak ada syarat khusus"


class Penggiling(AlatUji):
    """Contoh alat baru dengan biaya tambahan."""

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        return 25_000 * jumlah_hari


def test_biaya_semua_jenis_alat() -> None:
    alat : list[Sewaan] =  [
        AlatUji("A01", "Traktor", 250000),
        AlatUji("A02", "Pompa", 100000),
    ]
    daftar = DaftarHarga(alat)

    assert daftar.biaya_semua(2) == [
        ("Traktor", 500000),
        ("Pompa", 200000),
    ]


def test_termurah() -> None:
    alat : list[Sewaan]  = [
        AlatUji("A01", "Traktor", 250000),
        AlatUji("A02", "Pompa", 100000),
    ]
    daftar = DaftarHarga(alat)

    assert daftar.termurah(2).nama == "Pompa"


def test_total_bila_semua_disewa() -> None:
    alat : list[Sewaan] = [
        AlatUji("A01", "Traktor", 250000),
        AlatUji("A02", "Pompa", 100000),
    ]
    daftar = DaftarHarga(alat)

    assert daftar.total_bila_semua_disewa(2) == 700000


def test_daftar_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        DaftarHarga([])


def test_jumlah_alat() -> None:
    alat : list[Sewaan] = [
        AlatUji("A01", "Traktor", 250000),
        AlatUji("A02", "Pompa", 100000),
    ]
    daftar = DaftarHarga(alat)

    assert daftar.jumlah_alat == 2


def test_alat_jenis_baru_langsung_ikut_terhitung() -> None:
    daftar = DaftarHarga(
        [
            AlatUji("A01", "Traktor", 250000),
            AlatUji("A02", "Pompa", 100000),
            AlatUji("A03", "Perontok", 150000),
            Penggiling("PG-01", "Penggiling", 100000),
        ]
    )

    assert daftar.jumlah_alat == 4
    assert daftar.biaya_semua(1)[-1] == ("Penggiling", 125000)


def test_daftar_menyimpan_salinan_alat() -> None:
    alat: list[Sewaan] = [AlatUji("A01", "Traktor", 250000)]
    daftar = DaftarHarga(alat)

    alat.append(AlatUji("A02", "Pompa", 100000))

    assert daftar.jumlah_alat == 1


def test_biaya_traktor_memakai_ongkos_operator() -> None:
    traktor = Traktor("TR-01", "Traktor", 250000, 25)

    assert traktor.biaya_sewa(2) == 700000


def test_biaya_pompa_air_memakai_biaya_solar() -> None:
    pompa = PompaAir("PA-01", "Pompa Air", 100000, 100)

    assert pompa.biaya_sewa(2) == 242000


def test_biaya_perontok_minimal_dua_hari() -> None:
    perontok = Perontok("PR-01", "Perontok", 150000, 10)

    assert perontok.biaya_sewa(1) == 300000


def test_gerobak_memenuhi_kontrak_tapi_bukan_turunan() -> None:
    gerobak = GerobakDorong(20_000)

    assert isinstance(gerobak, Sewaan)
    assert not isinstance(gerobak, AlatTani)


def test_gerobak_dapat_dimasukkan_ke_daftar_harga() -> None:
    gerobak = GerobakDorong(20_000)
    daftar = DaftarHarga([gerobak])

    assert daftar.jumlah_alat == 1
    assert daftar.biaya_semua(2) == [("Gerobak Dorong", 40_000)]
