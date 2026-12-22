
"""Model domain: traktor yang disewakan UPJA."""

from typing import Final

from src.model.alat_tani import AlatTani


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
        super().__init__(kode, nama, tarif_harian)

        if tenaga_kuda <= 0:
            raise ValueError(
                f"tenaga kuda harus lebih dari nol, diterima {tenaga_kuda}"
            )

        self._tenaga_kuda = tenaga_kuda

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Biaya dasar ditambah ongkos operator setiap hari sewa."""
        dasar = super().biaya_sewa(jumlah_hari)
        return dasar + Traktor.ONGKOS_OPERATOR_HARIAN * jumlah_hari

    @classmethod
    def dari_baris_csv(cls, baris: str) -> "Traktor":
        """Membuat objek traktor dari baris pendataan."""
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != 4:
            raise ValueError(
                f"baris traktor harus berisi 4 bagian, diterima {len(bagian)}"
            )

        kode, nama, tarif, tenaga_kuda = bagian

        if not tarif.strip().isdigit():
            raise ValueError(
                f"tarif harus berupa angka, diterima '{tarif}'"
            )

        if not tenaga_kuda.strip().isdigit():
            raise ValueError(
                f"tenaga kuda harus berupa angka, diterima '{tenaga_kuda}'"
            )

        return cls(
            kode.strip(),
            nama.strip(),
            int(tarif.strip()),
            int(tenaga_kuda.strip()),
        )
