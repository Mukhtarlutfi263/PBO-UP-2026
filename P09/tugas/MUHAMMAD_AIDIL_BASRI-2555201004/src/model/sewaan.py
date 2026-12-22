
"""Kontrak struktural untuk objek yang dapat disewakan."""

from typing import Protocol, runtime_checkable


@runtime_checkable
class Sewaan(Protocol):
    """Kontrak minimal objek yang dapat dimasukkan ke daftar harga."""

    @property
    def kode(self) -> str:
        """Mengembalikan kode objek sewaan."""
        ...

    @property
    def nama(self) -> str:
        """Mengembalikan nama objek sewaan."""
        ...

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya sewa berdasarkan jumlah hari."""
        ...

    def keterangan(self) -> str:
        """Mengembalikan keterangan objek sewaan."""
        ...
