"""Model domain: mesin perontok padi yang disewakan UPJA."""

from typing import Final

from src.model.alat_tani import AlatTani
from src.model.galat import BarisPendataanRusak, DataTidakValid, TarifTidakValid


class Perontok(AlatTani):
    """Mesin perontok padi dengan minimum sewa dua hari."""

    MINIMUM_HARI_SEWA: Final[int] = 2

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        kapasitas: int,
    ) -> None:
        """Membuat objek mesin perontok."""
        super().__init__(kode, nama, tarif_harian)

        if kapasitas <= 0:
            raise DataTidakValid(
                f"kapasitas harus lebih dari nol, diterima {kapasitas}"
            )

        self._kapasitas = kapasitas

    def hari_ditagih(self, jumlah_hari: int) -> int:
        """Menentukan hari sewa dengan batas minimum."""
        return max(
            super().hari_ditagih(jumlah_hari),
            Perontok.MINIMUM_HARI_SEWA,
        )

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Mesin perontok tidak memiliki biaya tambahan harian."""
        return 0

    def syarat_pemakaian(self) -> str:
        """Syarat penyewaan mesin perontok."""
        return "Minimal sewa 2 hari dan ditempatkan di lahan datar"

    @classmethod
    def dari_baris_csv(cls, baris: str) -> "Perontok":
        """Membuat objek perontok dari baris data."""
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != 4:
            raise BarisPendataanRusak(
                f"baris perontok harus berisi 4 bagian, "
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