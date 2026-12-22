from src.model.alat_tani import AlatTani


class Perontok(AlatTani):
    """Mesin perontok dengan minimum masa sewa dua hari."""

    MINIMUM_HARI_SEWA = 2

    def hari_ditagih(self, jumlah_hari: int) -> int:
        """Menetapkan masa sewa minimal dua hari."""
        return max(jumlah_hari, self.MINIMUM_HARI_SEWA)

    def biaya_tambahan(self, _jumlah_hari: int) -> int:
        """Mesin perontok tidak memiliki biaya tambahan."""
        return 0

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan mesin perontok."""
        return "Penggunaan harus mengikuti petunjuk petugas UPJA."
