
"""Pengujian untuk subclass alat tani."""

import pytest
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor


def test_biaya_sewa_traktor() -> None:
    traktor = Traktor("T01", "Traktor", 150_000, 10)

    assert traktor.biaya_sewa(1) == 250_000
    assert traktor.biaya_sewa(3) == 750_000


def test_tenaga_kuda_invalid() -> None:
    with pytest.raises(ValueError):
        Traktor("T02", "Traktor", 150_000, 0)


def test_biaya_sewa_pompa_air() -> None:
    pompa = PompaAir("P01", "Pompa Air", 75_000, 600)

    assert pompa.biaya_sewa(1) == 201_000
    assert pompa.biaya_sewa(3) == 603_000


def test_debit_invalid() -> None:
    with pytest.raises(ValueError):
        PompaAir("P02", "Pompa Air", 75_000, 0)


def test_biaya_sewa_perontok() -> None:
    perontok = Perontok("R01", "Perontok", 200_000)

    assert perontok.biaya_sewa(1) == 400_000
    assert perontok.biaya_sewa(2) == 400_000
    assert perontok.biaya_sewa(3) == 600_000
