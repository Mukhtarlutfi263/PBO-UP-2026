"""Model domain: kontrak struktural untuk barang yang dapat disewakan."""

from typing import Protocol, runtime_checkable


@runtime_checkable
class Sewaan(Protocol):
    """Apa pun yang dapat disewakan UPJA."""

    @property
    def kode(self) -> str:
        """Kode unik barang sewaan."""
        ...

    @property
    def nama(self) -> str:
        """Nama barang sewaan."""
        ...

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung total biaya sewa untuk jumlah hari tertentu."""
        ...

    def keterangan(self) -> str:
        """Mengembalikan ringkasan informasi barang sewaan."""
        ...