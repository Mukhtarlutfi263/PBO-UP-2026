import pytest
from src.model.alat_tani import AlatTani
from src.model.traktor import Traktor


def test_membuat_traktor() -> None:
    traktor = Traktor("TR-01", "Traktor", 250000, 25)
    assert traktor.kode == "TR-01"
    assert traktor.nama == "Traktor"
    assert traktor.tenaga_kuda == 25


def test_traktor_mewarisi_alat_tani() -> None:
    traktor = Traktor("TR-01", "Traktor", 250000, 25)
    assert isinstance(traktor, AlatTani)


def test_biaya_sewa_traktor() -> None:
    traktor = Traktor("TR-01", "Traktor", 250000, 25)
    assert traktor.biaya_sewa(2) == 700000


def test_tenaga_kuda_nol_ditolak() -> None:
    with pytest.raises(ValueError):
        Traktor("TR-01", "Traktor", 250000, 0)


def test_tenaga_kuda_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        Traktor("TR-01", "Traktor", 250000, -10)


def test_traktor_memiliki_syarat_pemakaian() -> None:
    traktor = Traktor("TR-01", "Traktor", 250000, 25)

    assert traktor.syarat_pemakaian() == (
        "Harus dioperasikan oleh operator yang berpengalaman"
    )


def test_biaya_tambahan_traktor() -> None:
    traktor = Traktor("TR-01", "Traktor", 250000, 25)

    assert traktor.biaya_tambahan(3) == 300000
