"""Model domain: traktor yang disewakan UPJA."""

from typing import Final

from src.model.alat_tani import AlatTani
from src.model.galat import BarisPendataanRusak, DataTidakValid, TarifTidakValid


class Traktor(AlatTani):
    """Traktor roda dua. Wajib dioperasikan petugas UPJA."""

    ONGKOS_OPERATOR_HARIAN: Final[int] = 100_000

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        tenaga_kuda: int,
    ) -> None:
        """Membuat objek traktor dengan tenaga kuda tertentu."""
        super().__init__(kode, nama, tarif_harian)

        if tenaga_kuda <= 0:
            raise DataTidakValid(
                f"tenaga kuda harus lebih dari nol, diterima {tenaga_kuda}"
            )

        self._tenaga_kuda = tenaga_kuda

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Ongkos operator harian selama masa sewa."""
        return Traktor.ONGKOS_OPERATOR_HARIAN * jumlah_hari

    def syarat_pemakaian(self) -> str:
        """Syarat penyewaan traktor."""
        return "Wajib dioperasikan petugas UPJA"

    @classmethod
    def dari_baris_csv(cls, baris: str) -> "Traktor":
        """Membuat objek traktor dari baris pendataan."""
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != 4:
            raise BarisPendataanRusak(
                f"baris traktor harus berisi 4 bagian, diterima {len(bagian)}"
            )

        kode, nama, tarif, tenaga_kuda = bagian

        if not tarif.strip().isdigit():
            raise TarifTidakValid(
                f"tarif harus berupa angka, diterima '{tarif}'"
            )

        if not tenaga_kuda.strip().isdigit():
            raise DataTidakValid(
                f"tenaga kuda harus berupa angka, diterima '{tenaga_kuda}'"
            )

        return cls(
            kode.strip(),
            nama.strip(),
            int(tarif.strip()),
            int(tenaga_kuda.strip()),
        )