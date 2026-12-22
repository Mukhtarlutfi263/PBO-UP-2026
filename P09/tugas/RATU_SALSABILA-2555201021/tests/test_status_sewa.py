"""Pengujian Enum StatusSewa."""

import pytest

from src.model.status_sewa import StatusSewa


def test_status_dipesan_boleh_diubah() -> None:
    assert StatusSewa.DIPESAN.boleh_diubah() is True


def test_status_berjalan_boleh_diubah() -> None:
    assert StatusSewa.BERJALAN.boleh_diubah() is True


def test_status_selesai_tidak_boleh_diubah() -> None:
    assert StatusSewa.SELESAI.boleh_diubah() is False


def test_status_batal_tidak_boleh_diubah() -> None:
    assert StatusSewa.BATAL.boleh_diubah() is False


def test_status_tidak_valid_menghasilkan_value_error() -> None:
    with pytest.raises(ValueError):
        StatusSewa("seleai")