"""Mengelola perhitungan biaya sewa berbagai jenis objek."""

from collections.abc import Sequence

from src.format_nilai import sebagai_teks
from src.model.sewaan import Sewaan


class DaftarHarga:
    """Menyusun daftar harga berdasarkan kontrak Sewaan."""

    def __init__(self, alat: Sequence[Sewaan]) -> None:
        if not alat:
            raise ValueError(
                "daftar harga tidak dapat disusun dari daftar kosong"
            )
        self._alat = list(alat)

    def biaya_semua(self, jumlah_hari: int) -> list[tuple[str, int]]:
        """Menghitung biaya sewa setiap objek."""
        return [
            (alat.nama, alat.biaya_sewa(jumlah_hari))
            for alat in self._alat
        ]

    def termurah(self, jumlah_hari: int) -> Sewaan:
        """Mengembalikan objek dengan biaya sewa termurah."""
        return min(
            self._alat,
            key=lambda alat: alat.biaya_sewa(jumlah_hari),
        )

    def total_bila_semua_disewa(self, jumlah_hari: int) -> int:
        """Menghitung total biaya seluruh objek."""
        return sum(
            alat.biaya_sewa(jumlah_hari)
            for alat in self._alat
        )

    def tabel(self, jumlah_hari: int) -> str:
        """Menyusun tabel biaya sewa."""
        baris = [
            f"{nama}: {sebagai_teks(biaya)}"
            for nama, biaya in self.biaya_semua(jumlah_hari)
        ]
        return "\n".join(baris)
