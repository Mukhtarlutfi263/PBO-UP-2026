"""Status yang tersedia untuk transaksi penyewaan."""

from enum import Enum


class StatusSewa(Enum):
    """Empat keadaan yang mungkin dialami sebuah transaksi sewa."""

    DIPESAN = "dipesan"
    BERJALAN = "berjalan"
    SELESAI = "selesai"
    BATAL = "batal"

    def boleh_diubah(self) -> bool:
        """Memeriksa apakah transaksi masih dapat diubah."""
        return self in (
            StatusSewa.DIPESAN,
            StatusSewa.BERJALAN,
        )
