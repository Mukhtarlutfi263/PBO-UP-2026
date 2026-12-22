"""Model alat pertanian berupa traktor."""

from typing import Final

from src.model.alat_tani import AlatTani
from src.model.galat import DataTidakValid


class Traktor(AlatTani):
    """Traktor roda dua yang wajib dioperasikan petugas UPJA."""

    ONGKOS_OPERATOR_HARIAN: Final[int] = 100_000

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        tenaga_kuda: int,
    ) -> None:
        if not isinstance(tenaga_kuda, int) or isinstance(tenaga_kuda, bool):
            raise TypeError("Tenaga kuda harus berupa bilangan bulat.")
        if tenaga_kuda <= 0:
            raise DataTidakValid("Tenaga kuda harus lebih dari nol.")

        super().__init__(kode, nama, tarif_harian)
        self._tenaga_kuda = tenaga_kuda

    @property
    def tenaga_kuda(self) -> int:
        return self._tenaga_kuda

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung ongkos operator berdasarkan jumlah hari."""
        return self.ONGKOS_OPERATOR_HARIAN * jumlah_hari

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan traktor."""
        return "Harus dioperasikan oleh petugas UPJA."

    def keterangan(self) -> str:
        """Menampilkan informasi khusus traktor."""
        return (
            f"{super().keterangan()} | "
            f"{self.tenaga_kuda} HP | termasuk operator"
        )
