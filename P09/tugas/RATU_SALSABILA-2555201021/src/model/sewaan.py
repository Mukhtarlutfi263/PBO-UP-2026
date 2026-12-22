
"""Kontrak perilaku untuk objek yang dapat disewakan."""

from typing import Protocol, runtime_checkable


@runtime_checkable
class Sewaan(Protocol):
    """Kontrak untuk objek yang memiliki layanan penyewaan."""

    @property
    def kode(self) -> str:
        """Kode objek yang disewakan."""

    @property
    def nama(self) -> str:
        """Nama objek yang disewakan."""

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya penyewaan."""

    def keterangan(self) -> str:
        """Mengembalikan keterangan objek."""
