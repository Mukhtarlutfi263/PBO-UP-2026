"""Kontrak untuk semua objek yang dapat disewakan."""

from typing import Protocol, runtime_checkable


@runtime_checkable
class Sewaan(Protocol):
    """Apa pun yang dapat disewakan UPJA."""

    @property
    def kode(self) -> str:
        ...

    @property
    def nama(self) -> str:
        ...

    def biaya_sewa(self, jumlah_hari: int) -> int:
        ...

    def keterangan(self) -> str:
        ...
