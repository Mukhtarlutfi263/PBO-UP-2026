"""Status dalam proses penyewaan."""

from enum import Enum


class StatusSewa(Enum):
    """Mewakili status transaksi penyewaan."""

    DIPESAN = "dipesan"
    BERJALAN = "berjalan"
    SELESAI = "selesai"
    BATAL = "batal"

    def boleh_diubah(self) -> bool:
        """Memeriksa apakah status transaksi masih dapat diubah."""
        return self in {
            StatusSewa.DIPESAN,
            StatusSewa.BERJALAN,
        }
