"""Pengujian hierarki alat pertanian."""

import pytest
from src.model.alat_tani import AlatTani
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor


def test_traktor_merupakan_turunan_alat_tani() -> None:
    alat = Traktor("TR-01", "Traktor", 150_000, 12)
    assert isinstance(alat, AlatTani)


def test_pompa_air_merupakan_turunan_alat_tani() -> None:
    alat = PompaAir("PA-01", "Pompa Air", 100_000, 100)
    assert isinstance(alat, AlatTani)


def test_perontok_merupakan_turunan_alat_tani() -> None:
    alat = Perontok("PR-01", "Perontok", 120_000, 500)
    assert isinstance(alat, AlatTani)


def test_traktor_menyimpan_data_dengan_benar() -> None:
    alat = Traktor("TR-01", "Traktor", 150_000, 12)
    assert alat.kode == "TR-01"
    assert alat.nama == "Traktor"
    assert alat.tarif_harian == 150_000
    assert alat.tenaga_kuda == 12


def test_traktor_menolak_tenaga_kuda_nol() -> None:
    with pytest.raises(ValueError):
        Traktor("TR-01", "Traktor", 150_000, 0)


def test_traktor_menolak_tenaga_kuda_negatif() -> None:
    with pytest.raises(ValueError):
        Traktor("TR-01", "Traktor", 150_000, -5)


def test_traktor_menghitung_biaya_operator() -> None:
    alat = Traktor("TR-01", "Traktor", 150_000, 12)
    assert alat.biaya_tambahan(2) == 200_000


def test_traktor_menghitung_biaya_sewa() -> None:
    alat = Traktor("TR-01", "Traktor", 150_000, 12)
    assert alat.biaya_sewa(2) == 500_000


def test_traktor_memiliki_syarat_pemakaian() -> None:
    alat = Traktor("TR-01", "Traktor", 150_000, 12)
    assert "petugas UPJA" in alat.syarat_pemakaian()


def test_traktor_memiliki_keterangan_khusus() -> None:
    alat = Traktor("TR-01", "Traktor", 150_000, 12)
    assert "12 HP" in alat.keterangan()


def test_pompa_air_menyimpan_debit() -> None:
    alat = PompaAir("PA-01", "Pompa Air", 100_000, 100)
    assert alat.debit == 100


def test_pompa_air_menolak_debit_nol() -> None:
    with pytest.raises(ValueError):
        PompaAir("PA-01", "Pompa Air", 100_000, 0)


def test_pompa_air_menolak_debit_negatif() -> None:
    with pytest.raises(ValueError):
        PompaAir("PA-01", "Pompa Air", 100_000, -10)


def test_pompa_air_menolak_debit_desimal() -> None:
    with pytest.raises(TypeError):
        PompaAir("PA-01", "Pompa Air", 100_000, 10.5)  # type: ignore[arg-type]


def test_pompa_air_menghitung_konsumsi_solar() -> None:
    alat = PompaAir("PA-01", "Pompa Air", 100_000, 100)
    assert alat.konsumsi_solar_harian() == 3


def test_pompa_air_menghitung_biaya_tambahan() -> None:
    alat = PompaAir("PA-01", "Pompa Air", 100_000, 100)
    assert alat.biaya_tambahan(2) == 42_000


def test_pompa_air_menghitung_biaya_sewa() -> None:
    alat = PompaAir("PA-01", "Pompa Air", 100_000, 100)
    assert alat.biaya_sewa(2) == 242_000


def test_pompa_air_membaca_csv_valid() -> None:
    alat = PompaAir.dari_baris_csv("PA-02;Pompa Besar;200000;150")
    assert alat.kode == "PA-02"
    assert alat.nama == "Pompa Besar"
    assert alat.tarif_harian == 200_000
    assert alat.debit == 150


def test_pompa_air_menolak_csv_dengan_kolom_kurang() -> None:
    with pytest.raises(ValueError):
        PompaAir.dari_baris_csv("PA-02;Pompa Besar;200000")


def test_pompa_air_menolak_csv_dengan_angka_salah() -> None:
    with pytest.raises(ValueError):
        PompaAir.dari_baris_csv("PA-02;Pompa Besar;mahal;150")


def test_pompa_air_memiliki_syarat_pemakaian() -> None:
    alat = PompaAir("PA-01", "Pompa Air", 100_000, 100)
    assert "bahan bakar" in alat.syarat_pemakaian()


def test_perontok_menyimpan_kapasitas() -> None:
    alat = Perontok("PR-01", "Perontok", 120_000, 500)
    assert alat.kapasitas == 500


def test_perontok_menolak_kapasitas_nol() -> None:
    with pytest.raises(ValueError):
        Perontok("PR-01", "Perontok", 120_000, 0)


def test_perontok_menolak_kapasitas_negatif() -> None:
    with pytest.raises(ValueError):
        Perontok("PR-01", "Perontok", 120_000, -5)


def test_perontok_menolak_kapasitas_desimal() -> None:
    with pytest.raises(TypeError):
        Perontok("PR-01", "Perontok", 120_000, 10.5)  # type: ignore[arg-type]


def test_perontok_minimum_tagihan_dua_hari() -> None:
    alat = Perontok("PR-01", "Perontok", 120_000, 500)
    assert alat.biaya_sewa(1) == 240_000


def test_perontok_tagihan_tiga_hari() -> None:
    alat = Perontok("PR-01", "Perontok", 120_000, 500)
    assert alat.biaya_sewa(3) == 360_000


def test_perontok_membaca_csv_valid() -> None:
    alat = Perontok.dari_baris_csv("PR-02;Perontok Besar;180000;600")
    assert alat.kode == "PR-02"
    assert alat.kapasitas == 600


def test_perontok_menolak_csv_dengan_kolom_kurang() -> None:
    with pytest.raises(ValueError):
        Perontok.dari_baris_csv("PR-02;Perontok Besar;180000")


def test_perontok_menolak_csv_dengan_angka_salah() -> None:
    with pytest.raises(ValueError):
        Perontok.dari_baris_csv("PR-02;Perontok Besar;180000;besar")


def test_perontok_memiliki_syarat_pemakaian() -> None:
    alat = Perontok("PR-01", "Perontok", 120_000, 500)
    assert "datar dan kering" in alat.syarat_pemakaian()
