
"""Mengelola daftar harga berbagai objek yang dapat disewakan."""

from collections.abc import Sequence

from src.model.sewaan import Sewaan


class DaftarHarga:
    """Menyediakan perhitungan dan informasi daftar harga sewa."""

    def __init__(self, alat: Sequence[Sewaan]) -> None:
        if not alat:
            raise ValueError(
                "daftar harga tidak dapat disusun dari daftar kosong"
            )

        self._alat = list(alat)

    @property
    def jumlah_alat(self) -> int:
        return len(self._alat)

    def biaya_semua(self, jumlah_hari: int) -> list[tuple[str, int]]:
        return [
            (alat.nama, alat.biaya_sewa(jumlah_hari))
            for alat in self._alat
        ]

    def harga_satu_alat(
        self,
        kode: str,
        jumlah_hari: int,
    ) -> tuple[str, int] | None:
        for alat in self._alat:
            if alat.kode == kode:
                return alat.nama, alat.biaya_sewa(jumlah_hari)

        return None

    def termurah(self, jumlah_hari: int) -> Sewaan:
        return min(
            self._alat,
            key=lambda alat: alat.biaya_sewa(jumlah_hari),
        )

    def total_bila_semua_disewa(self, jumlah_hari: int) -> int:
        return sum(
            alat.biaya_sewa(jumlah_hari)
            for alat in self._alat
        )

    @staticmethod
    def _format_rupiah(nilai: int) -> str:
        return f"Rp{nilai:,}".replace(",", ".")

    def tabel(self, jumlah_hari: int) -> str:
        baris = [
            f"Daftar harga sewa untuk {jumlah_hari} hari:"
        ]

        for nama, biaya in self.biaya_semua(jumlah_hari):
            baris.append(
                f"{nama}: {self._format_rupiah(biaya)}"
            )

        return "\n".join(baris)
