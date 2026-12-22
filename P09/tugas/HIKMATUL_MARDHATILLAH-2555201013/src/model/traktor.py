from typing import Final

from src.model.alat_tani import AlatTani


class Traktor(AlatTani):
    """Traktor roda dua. Wajib dioperasikan petugas UPJA."""

    ONGKOS_OPERATOR_HARIAN: Final[int] = 100_000

    def __init__(
        self, kode: str, nama: str, tarif_harian: int, tenaga_kuda: int
    ) -> None:
        super().__init__(kode, nama, tarif_harian)
        if tenaga_kuda <= 0:
            raise ValueError(
                f"tenaga kuda harus lebih dari nol, diterima {tenaga_kuda}"
            )
        self._tenaga_kuda = tenaga_kuda

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung ongkos operator selama masa sewa."""
        return self.ONGKOS_OPERATOR_HARIAN * jumlah_hari

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan traktor."""
        return "Wajib dioperasikan oleh petugas UPJA."
