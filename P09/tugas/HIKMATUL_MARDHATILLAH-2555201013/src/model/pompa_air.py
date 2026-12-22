from typing import Final

from src.model.alat_tani import AlatTani


class PompaAir(AlatTani):
    """Pompa air dengan biaya bahan bakar berdasarkan debit."""

    HARGA_SOLAR_PER_LITER: Final[int] = 7_000

    def __init__(
        self, kode: str, nama: str, tarif_harian: int, debit: int
    ) -> None:
        super().__init__(kode, nama, tarif_harian)
        if debit <= 0:
            raise ValueError(f"Debit harus lebih dari nol, diterima {debit}")
        self._debit = debit

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung biaya solar selama masa sewa."""
        konsumsi_solar = (self._debit * 3) // 100
        biaya_solar = konsumsi_solar * self.HARGA_SOLAR_PER_LITER
        return biaya_solar * jumlah_hari

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan pompa air."""
        return "Bahan bakar solar harus tersedia."
