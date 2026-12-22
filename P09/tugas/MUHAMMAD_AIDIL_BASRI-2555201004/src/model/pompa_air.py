
"""Model domain: pompa air sebagai alat pertanian."""

from typing import Final

from src.model.alat_tani import AlatTani


class PompaAir(AlatTani):
    """Alat pertanian berupa pompa air yang menggunakan bahan bakar solar."""

    HARGA_SOLAR_PER_LITER: Final[int] = 7_000
    LITER_PER_SERATUS_DEBIT: Final[int] = 3

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        debit: int,
    ) -> None:
        super().__init__(kode, nama, tarif_harian)

        if debit <= 0:
            raise ValueError("debit pompa harus lebih dari 0")

        self._debit = debit

    @property
    def debit(self) -> int:
        return self._debit

    def konsumsi_solar_harian(self) -> int:
        return (
            self._debit * self.LITER_PER_SERATUS_DEBIT
        ) // 100

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        return (
            self.konsumsi_solar_harian()
            * self.HARGA_SOLAR_PER_LITER
            * jumlah_hari
        )

    def syarat_pemakaian(self) -> str:
        return "Penggunaan pompa air memerlukan bahan bakar solar."

    def keterangan(self) -> str:
        return (
            f"{super().keterangan()} - "
            f"{self._debit} L/mnt - "
            f"±{self.konsumsi_solar_harian()} L solar/hari"
        )
