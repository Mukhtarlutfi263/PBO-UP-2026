from src.model.alat_tani import AlatTani


class PompaAir(AlatTani):
    """Alat pertanian berupa pompa air yang menggunakan solar."""

    HARGA_SOLAR_PER_LITER = 7_000
    LITER_PER_SERATUS_DEBIT = 3

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        debit: int,
    ) -> None:
        super().__init__(kode, nama, tarif_harian)

        if debit <= 0:
            raise ValueError("Debit harus lebih dari 0.")

        self._debit = debit

    def konsumsi_solar_harian(self) -> int:
        """Menghitung kebutuhan solar berdasarkan debit pompa."""
        return (self._debit * self.LITER_PER_SERATUS_DEBIT) // 100

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung biaya solar sesuai lama sewa."""
        return (
            self.konsumsi_solar_harian()
            * self.HARGA_SOLAR_PER_LITER
            * jumlah_hari
        )

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat pemakaian pompa air."""
        return "Bahan bakar solar ditanggung penyewa."

    def keterangan(self) -> str:
        """Menampilkan keterangan khusus pompa air."""
        return (
            f"{super().keterangan()} · "
            f"{self._debit} L/mnt · "
            f"±{self.konsumsi_solar_harian()} L solar/hari"
        )
