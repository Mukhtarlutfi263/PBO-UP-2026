"""Model satu baris objek dalam transaksi penyewaan."""

from src.format_nilai import sebagai_teks
from src.model.sewaan import Sewaan


class BarisSewa:
    """Satu objek sewaan beserta snapshot keterangannya."""

    def __init__(self, alat: Sewaan, jumlah_hari: int) -> None:
        if jumlah_hari <= 0:
            raise ValueError(
                f"jumlah hari harus lebih dari nol, diterima {jumlah_hari}"
            )

        self._alat = alat
        self._jumlah_hari = jumlah_hari
        self._kode_alat = alat.kode
        self._nama_alat = alat.nama
        self._biaya_saat_sewa = alat.biaya_sewa(jumlah_hari)

    @property
    def alat(self) -> Sewaan:
        return self._alat

    @property
    def jumlah_hari(self) -> int:
        return self._jumlah_hari

    @property
    def kode_alat(self) -> str:
        return self._kode_alat

    @property
    def nama_alat(self) -> str:
        return self._nama_alat

    @property
    def biaya_saat_sewa(self) -> int:
        return self._biaya_saat_sewa

    def subtotal(self) -> int:
        """Mengembalikan biaya yang sudah disimpan saat penyewaan."""
        return self._biaya_saat_sewa

    def baris_nota(self) -> str:
        """Menyusun rincian biaya dalam nota."""
        biaya = sebagai_teks(self._biaya_saat_sewa)
        return (
            f"{self._nama_alat:<30}"
            f"{self._jumlah_hari:>3} hr"
            f" = {biaya:>12}"
        )
