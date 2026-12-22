
"""Status yang digunakan dalam transaksi penyewaan."""

from enum import Enum


class StatusSewa(Enum):
    """Mewakili tahapan status sebuah transaksi sewa."""

    DIPESAN = "dipesan"
    BERJALAN = "berjalan"
    SELESAI = "selesai"
    BATAL = "batal"

    def boleh_diubah(self) -> bool:
        """Menentukan apakah transaksi masih boleh diubah."""
        return self in {
            StatusSewa.DIPESAN,
            StatusSewa.BERJALAN,
        }
