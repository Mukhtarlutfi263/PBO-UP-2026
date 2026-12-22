
import pytest
from src.model.alat_tani import AlatTani
from src.model.daftar_harga import DaftarHarga
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor


def test_biaya_semua_jenis_alat() -> None:
    alat = [
        AlatTani("A01", "Traktor", 250000),
        AlatTani("A02", "Pompa", 100000),
    ]
    daftar = DaftarHarga(alat)

    assert daftar.biaya_semua(2) == [
        ("Traktor", 500000),
        ("Pompa", 200000),
    ]


def test_termurah() -> None:
    alat = [
        AlatTani("A01", "Traktor", 250000),
        AlatTani("A02", "Pompa", 100000),
    ]
    daftar = DaftarHarga(alat)

    assert daftar.termurah(2).nama == "Pompa"


def test_total_bila_semua_disewa() -> None:
    alat = [
        AlatTani("A01", "Traktor", 250000),
        AlatTani("A02", "Pompa", 100000),
    ]
    daftar = DaftarHarga(alat)

    assert daftar.total_bila_semua_disewa(2) == 700000


def test_daftar_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        DaftarHarga([])


def test_jumlah_alat() -> None:
    alat = [
        AlatTani("A01", "Traktor", 250000),
        AlatTani("A02", "Pompa", 100000),
    ]
    daftar = DaftarHarga(alat)

    assert daftar.jumlah_alat == 2


def test_alat_jenis_baru_langsung_ikut_terhitung() -> None:
    class Penggiling(AlatTani):
        def biaya_sewa(self, jumlah_hari: int) -> int:
            return super().biaya_sewa(jumlah_hari) + 25000

    daftar = DaftarHarga(
        [
            AlatTani("A01", "Traktor", 250000),
            AlatTani("A02", "Pompa", 100000),
            AlatTani("A03", "Perontok", 150000),
            Penggiling("PG-01", "Penggiling", 100000),
        ]
    )

    assert daftar.jumlah_alat == 4
    assert daftar.biaya_semua(1)[-1] == ("Penggiling", 125000)


def test_daftar_menyimpan_salinan_alat() -> None:
    alat = [AlatTani("A01", "Traktor", 250000)]
    daftar = DaftarHarga(alat)

    alat.append(AlatTani("A02", "Pompa", 100000))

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
