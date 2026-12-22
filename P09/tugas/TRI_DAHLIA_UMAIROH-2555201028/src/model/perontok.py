from src.model.alat_tani import AlatTani


class Perontok(AlatTani):
    """Mesin perontok dengan ketentuan minimum sewa dua hari."""

    MINIMUM_HARI_SEWA = 2

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        kapasitas: int,
    ) -> None:
        super().__init__(kode, nama, tarif_harian)

        if kapasitas <= 0:
            raise ValueError("Kapasitas harus lebih dari 0.")

        self._kapasitas = kapasitas

    def hari_ditagih(self, jumlah_hari: int) -> int:
        """Menentukan jumlah hari yang ditagihkan."""
        if jumlah_hari < 1:
            raise ValueError("Lama sewa minimal 1 hari.")
        return max(jumlah_hari, self.MINIMUM_HARI_SEWA)

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Mesin perontok tidak memiliki biaya tambahan."""
        return 0

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat pemakaian mesin perontok."""
        return "Lama sewa minimal dua hari."

    def keterangan(self) -> str:
        """Menampilkan keterangan khusus mesin perontok."""
        return (
            f"{super().keterangan()} · "
            f"{self._kapasitas} kg/jam · minimum 2 hari"
        )
