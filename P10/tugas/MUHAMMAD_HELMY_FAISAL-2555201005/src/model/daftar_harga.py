"""Model domain: daftar harga sewa berbasis kontrak Sewaan."""

from src.model.galat import DataTidakValid
from src.model.sewaan import Sewaan


class DaftarHarga:
    """Menyusun daftar harga tanpa perlu tahu jenis alatnya satu per satu."""

    def __init__(self, alat: list[Sewaan]) -> None:
        """Menyimpan salinan daftar barang sewaan."""
        if not alat:
            raise DataTidakValid("daftar harga tidak dapat disusun dari daftar kosong")
        self._alat: list[Sewaan] = list(alat)

    def biaya_semua(self, jumlah_hari: int) -> list[tuple[str, int]]:
        """Mengembalikan daftar pasangan nama dan biaya sewa."""
        return [(alat.nama, alat.biaya_sewa(jumlah_hari)) for alat in self._alat]

    def termurah(self, jumlah_hari: int) -> Sewaan:
        """Mencari barang sewaan dengan biaya terendah."""
        return min(self._alat, key=lambda alat: alat.biaya_sewa(jumlah_hari))

    def total_bila_semua_disewa(self, jumlah_hari: int) -> int:
        """Menjumlahkan biaya sewa seluruh barang dalam daftar."""
        return sum(alat.biaya_sewa(jumlah_hari) for alat in self._alat)

    def tabel(self, jumlah_hari: int) -> str:
        """Menyusun tampilan daftar harga per baris."""
        return "\n".join(
            f"{alat.nama}: Rp{alat.biaya_sewa(jumlah_hari):,}".replace(",", ".")
            for alat in self._alat
        )