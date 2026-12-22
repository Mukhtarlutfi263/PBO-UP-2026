"""Model mesin perontok sebagai jenis alat pertanian."""

from typing import Final

from src.model.alat_tani import AlatTani


class Perontok(AlatTani):
    """Mewakili mesin perontok dengan minimal sewa dua hari."""

    MINIMAL_HARI_SEWA: Final[int] = 2
    JUMLAH_KOLOM_CSV_PERONTOK: Final[int] = 4

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        kapasitas: int,
    ) -> None:
        super().__init__(kode, nama, tarif_harian)

        if kapasitas <= 0:
            raise ValueError("Kapasitas harus lebih dari nol")

        self._kapasitas = kapasitas

    @property
    def kapasitas(self) -> int:
        return self._kapasitas

    @classmethod
    def dari_baris_csv(cls, baris: str) -> Perontok:
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != cls.JUMLAH_KOLOM_CSV_PERONTOK:
            raise ValueError("Data perontok harus berisi 4 bagian")

        kode, nama, tarif, kapasitas = bagian

        try:
            nilai_tarif = int(tarif.strip())
            nilai_kapasitas = int(kapasitas.strip())
        except ValueError as exc:
            raise ValueError(
                "Tarif dan kapasitas harus berupa angka"
            ) from exc

        return cls(
            kode.strip(),
            nama.strip(),
            nilai_tarif,
            nilai_kapasitas,
        )

    def biaya_tambahan(self, _jumlah_hari: int) -> int:
        return 0

    def syarat_pemakaian(self) -> str:
        return "Kapasitas mesin harus sesuai dengan kebutuhan panen"

    def hari_ditagih(self, jumlah_hari: int) -> int:
        return max(
            super().hari_ditagih(jumlah_hari),
            self.MINIMAL_HARI_SEWA,
        )
