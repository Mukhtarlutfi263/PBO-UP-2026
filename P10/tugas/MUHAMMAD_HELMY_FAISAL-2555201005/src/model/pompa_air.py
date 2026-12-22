"""Model domain: pompa air yang disewakan UPJA."""

from typing import Final

from src.model.alat_tani import AlatTani
from src.model.galat import BarisPendataanRusak, DataTidakValid, TarifTidakValid


class PompaAir(AlatTani):
    """Pompa air bermesin. Penyewa dikenakan biaya solar sesuai debit."""

    HARGA_SOLAR_PER_LITER: Final[int] = 7_000
    LITER_PER_SERATUS_DEBIT: Final[int] = 3

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        debit: int,
    ) -> None:
        """Membuat objek pompa air."""
        super().__init__(kode, nama, tarif_harian)

        if debit <= 0:
            raise DataTidakValid(
                f"debit harus lebih dari nol, diterima {debit}"
            )

        self._debit = debit

    def konsumsi_solar_harian(self) -> int:
        """Perkiraan pemakaian solar dalam liter untuk satu hari."""
        return (
            self._debit * PompaAir.LITER_PER_SERATUS_DEBIT
        ) // 100

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Biaya bahan bakar solar selama masa sewa."""
        biaya_solar_per_hari = (
            self.konsumsi_solar_harian()
            * PompaAir.HARGA_SOLAR_PER_LITER
        )
        return biaya_solar_per_hari * jumlah_hari

    def syarat_pemakaian(self) -> str:
        """Syarat penyewaan pompa air."""
        return "Penyewa menyediakan selang dan bahan bakar solar"

    @classmethod
    def dari_baris_csv(cls, baris: str) -> "PompaAir":
        """Membuat objek pompa air dari baris pendataan."""
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != 4:
            raise BarisPendataanRusak(
                f"baris pompa air harus berisi 4 bagian, "
                f"diterima {len(bagian)}"
            )

        kode, nama, tarif, kapasitas = bagian

        if not tarif.strip().isdigit():
            raise TarifTidakValid(
                f"tarif harus berupa angka, diterima '{tarif}'"
            )

        if not kapasitas.strip().isdigit():
            raise DataTidakValid(
                f"kapasitas harus berupa angka, diterima '{kapasitas}'"
            )

        return cls(
            kode.strip(),
            nama.strip(),
            int(tarif.strip()),
            int(kapasitas.strip()),
        )