
"""Model domain: mesin perontok padi yang disewakan UPJA."""

from typing import Final

from src.model.alat_tani import AlatTani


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
            raise ValueError(
                f"kapasitas harus lebih dari nol, diterima {kapasitas}"
            )

        self._kapasitas = kapasitas

    def hari_ditagih(self, jumlah_hari: int) -> int:
        """Menentukan hari sewa dengan batas minimum."""
        return max(jumlah_hari, Perontok.MINIMUM_HARI_SEWA)

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya dengan minimum sewa dua hari."""
        return super().biaya_sewa(self.hari_ditagih(jumlah_hari))

    @classmethod
    def dari_baris_csv(cls, baris: str) -> "Perontok":
        """Membuat objek perontok dari baris data."""
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != 4:
            raise ValueError(
                f"baris perontok harus berisi 4 bagian, "
                f"diterima {len(bagian)}"
            )

        kode, nama, tarif, kapasitas = bagian

        if not tarif.strip().isdigit():
            raise ValueError(
                f"tarif harus berupa angka, diterima '{tarif}'"
            )

        if not kapasitas.strip().isdigit():
            raise ValueError(
                f"kapasitas harus berupa angka, diterima '{kapasitas}'"
            )

        return cls(
            kode.strip(),
            nama.strip(),
            int(tarif.strip()),
            int(kapasitas.strip()),
        )
