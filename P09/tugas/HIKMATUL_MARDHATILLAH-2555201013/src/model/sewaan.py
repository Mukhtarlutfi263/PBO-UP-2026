"""Kontrak struktural untuk semua objek yang dapat disewakan."""

from typing import Protocol, runtime_checkable


@runtime_checkable
class Sewaan(Protocol):
    """Kontrak perilaku objek yang dapat disewakan."""

    @property
    def kode(self) -> str:
        """Kode objek sewaan."""

    @property
    def nama(self) -> str:
        """Nama objek sewaan."""

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya sewa."""

    def keterangan(self) -> str:
        """Mengembalikan keterangan objek sewaan."""
