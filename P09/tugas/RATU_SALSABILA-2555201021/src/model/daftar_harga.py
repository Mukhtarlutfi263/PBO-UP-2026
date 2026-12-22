"""Kumpulan objek sewaan yang dihitung biayanya secara polimorfik."""

from collections.abc import Sequence

from src.model.sewaan import Sewaan


class DaftarHarga:
    """Menghitung biaya sewa sekumpulan objek."""

    def __init__(self, alat: Sequence[Sewaan]) -> None:
        if not alat:
            raise ValueError("Daftar harga tidak dapat disusun dari daftar kosong.")
        self._alat = list(alat)

    @property
    def jumlah_alat(self) -> int:
        """Mengembalikan jumlah objek dalam daftar."""
        return len(self._alat)

    def total_bila_semua_disewa(self, jumlah_hari: int) -> int:
        return sum(
            alat.biaya_sewa(jumlah_hari)
            for alat in self._alat
        )

    def biaya_semua(self, jumlah_hari: int) -> list[tuple[str, int]]:
        return [
            (alat.nama, alat.biaya_sewa(jumlah_hari))
            for alat in self._alat
        ]

    def termurah(self, jumlah_hari: int) -> Sewaan:
        return min(
            self._alat,
            key=lambda alat: alat.biaya_sewa(jumlah_hari),
        )

    def cari_kode(self, kode: str) -> Sewaan | None:
        """Mencari objek berdasarkan kode."""
        for alat in self._alat:
            if alat.kode.upper() == kode.upper():
                return alat
        return None

    def tabel(self, jumlah_hari: int) -> str:
        baris = [
            f"{'KODE':<10} {'NAMA':<25} {'BIAYA':>12}",
            "-" * 50,
        ]

        for alat in self._alat:
            biaya = alat.biaya_sewa(jumlah_hari)
            baris.append(
                f"{alat.kode:<10} {alat.nama:<25} Rp{biaya:>10,}"
            )

        return "\n".join(baris)