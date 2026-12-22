"""Mengelola perhitungan harga berbagai objek sewaan."""

from src.model.sewaan import Sewaan


class DaftarHarga:
    """Menghitung dan membandingkan biaya berbagai objek sewaan."""

    def __init__(self, daftar: list[Sewaan]) -> None:
        """Menyimpan daftar objek untuk perhitungan."""
        if not daftar:
            raise ValueError("daftar sewaan tidak boleh kosong")
        self._daftar = list(daftar)

    def biaya_semua(self, jumlah_hari: int) -> list[tuple[str, int]]:
        """Mengembalikan nama dan biaya sewa setiap objek."""
        return [
            (alat.nama, alat.biaya_sewa(jumlah_hari))
            for alat in self._daftar
        ]

    def termurah(self, jumlah_hari: int) -> Sewaan:
        """Mengembalikan objek dengan biaya sewa paling murah."""
        return min(
            self._daftar,
            key=lambda alat: alat.biaya_sewa(jumlah_hari),
        )

    def total_bila_semua_disewa(self, jumlah_hari: int) -> int:
        """Menghitung total biaya sewa seluruh objek."""
        return sum(
            alat.biaya_sewa(jumlah_hari)
            for alat in self._daftar
        )
