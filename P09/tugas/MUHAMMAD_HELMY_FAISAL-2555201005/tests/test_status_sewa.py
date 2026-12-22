"""Pengujian untuk Enum StatusSewa."""

import pytest

from src.model.status_sewa import StatusSewa


def test_anggota_status_sewa_valid() -> None:
    """Memastikan keempat nilai teks valid diterima oleh Enum."""
    assert StatusSewa("dipesan") == StatusSewa.DIPESAN
    assert StatusSewa("berjalan") == StatusSewa.BERJALAN
    assert StatusSewa("selesai") == StatusSewa.SELESAI
    assert StatusSewa("batal") == StatusSewa.BATAL


def test_status_salah_ketik_ditolak() -> None:
    """Salah ketik teks status harus menimbulkan ValueError."""
    with pytest.raises(ValueError):
        StatusSewa("seleai")


def test_aturan_boleh_diubah() -> None:
    """Hanya status DIPESAN dan BERJALAN yang masih boleh diubah."""
    assert StatusSewa.DIPESAN.boleh_diubah() is True
    assert StatusSewa.BERJALAN.boleh_diubah() is True
    assert StatusSewa.SELESAI.boleh_diubah() is False
    assert StatusSewa.BATAL.boleh_diubah() is False