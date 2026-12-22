"""Model penyusunan daftar harga objek sewaan."""

from src.model.galat import DataTidakValid
from src.model.sewaan import Sewaan


class DaftarHarga:
    """Menyusun dan membandingkan harga berbagai objek sewaan."""

    def __init__(self, alat: list[Sewaan]) -> None:
        if not alat:
            raise DataTidakValid(
                "daftar harga tidak dapat disusun dari daftar kosong"
            )

        self._alat = list(alat)

    def biaya_semua(self, jumlah_hari: int) -> list[tuple[str, int]]:
        """Menghitung biaya sewa seluruh objek."""
        return [
            (alat.nama, alat.biaya_sewa(jumlah_hari))
            for alat in self._alat
        ]

    def termurah(self, jumlah_hari: int) -> Sewaan:
        """Mengembalikan objek dengan biaya sewa paling murah."""
        return min(
            self._alat,
            key=lambda alat: alat.biaya_sewa(jumlah_hari),
        )

    def total_bila_semua_disewa(self, jumlah_hari: int) -> int:
        """Menghitung total jika semua objek disewa."""
        return sum(
            alat.biaya_sewa(jumlah_hari)
            for alat in self._alat
        )
