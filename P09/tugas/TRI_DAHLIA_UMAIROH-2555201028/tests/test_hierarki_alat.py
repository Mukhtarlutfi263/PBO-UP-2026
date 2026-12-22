import pytest

from src.model.traktor import Traktor
from src.model.pompa_air import PompaAir
from src.model.perontok import Perontok


def test_traktor_menghitung_biaya_operator() -> None:
    alat = Traktor("TR-01", "Traktor", 150_000, 8)
    assert alat.biaya_sewa(1) == 250_000
    assert alat.biaya_sewa(3) == 750_000


def test_traktor_menolak_tenaga_kuda_nol() -> None:
    with pytest.raises(ValueError):
        Traktor("TR-02", "Traktor", 150_000, 0)


def test_pompa_air_menghitung_solar() -> None:
    alat = PompaAir("PA-01", "Pompa", 75_000, 600)
    assert alat.konsumsi_solar_harian() == 18
    assert alat.biaya_sewa(1) == 201_000
    assert alat.biaya_sewa(3) == 603_000


def test_pompa_air_menolak_debit_nol() -> None:
    with pytest.raises(ValueError):
        PompaAir("PA-02", "Pompa", 75_000, 0)


def test_perontok_minimum_dua_hari() -> None:
    alat = Perontok("PR-01", "Perontok", 200_000, 900)
    assert alat.hari_ditagih(1) == 2
    assert alat.biaya_sewa(1) == 400_000
    assert alat.biaya_sewa(3) == 600_000


def test_perontok_menolak_kapasitas_nol() -> None:
    with pytest.raises(ValueError):
        Perontok("PR-02", "Perontok", 200_000, 0)


def test_str_menampilkan_keterangan_subkelas() -> None:
    alat = Traktor("TR-03", "Traktor", 150_000, 8)
    assert "8 HP" in str(alat)


def test_repr_menampilkan_nama_kelas() -> None:
    alat = Traktor("TR-04", "Traktor", 150_000, 8)
    assert "Traktor(" in repr(alat)


def test_dua_alat_dengan_kode_sama_dianggap_sama() -> None:
    pertama = Traktor("AT-01", "Traktor", 50_000, 8)
    kedua = Traktor("AT-01", "Traktor Lain", 60_000, 10)
    assert pertama == kedua


def test_alat_bisa_digunakan_sebagai_kunci_dict() -> None:
    alat = Traktor("AT-02", "Traktor", 50_000, 8)
    data = {alat: "tersedia"}
    assert data[alat] == "tersedia"


def test_alat_tidak_sama_dengan_objek_lain() -> None:
    alat = Traktor("AT-03", "Traktor", 50_000, 8)
    assert alat != "AT-03"


def test_kode_sama_memiliki_hash_sama() -> None:
    pertama = Traktor("AT-04", "Traktor", 50_000, 8)
    kedua = Traktor("AT-04", "Traktor Lain", 60_000, 10)
    assert hash(pertama) == hash(kedua)
