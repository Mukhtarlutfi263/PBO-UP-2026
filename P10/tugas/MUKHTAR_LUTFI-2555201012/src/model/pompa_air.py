"""Model alat pertanian berupa pompa air."""

from typing import Final

from src.model.alat_tani import AlatTani
from src.model.galat import BarisPendataanRusak, DataTidakValid


class PompaAir(AlatTani):
    """Pompa air dengan tambahan biaya bahan bakar."""

    HARGA_SOLAR_PER_LITER: Final[int] = 7_000
    LITER_PER_SERATUS_DEBIT: Final[int] = 3
    JUMLAH_KOLOM_CSV: Final[int] = 4

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        debit: int,
    ) -> None:
        if not isinstance(debit, int) or isinstance(debit, bool):
            raise TypeError("Debit pompa harus berupa bilangan bulat.")
        if debit <= 0:
            raise DataTidakValid("Debit pompa harus lebih dari nol.")

        super().__init__(kode, nama, tarif_harian)
        self._debit = debit

    @classmethod
    def dari_baris_csv(cls, baris: str) -> PompaAir:
        """Membuat objek PompaAir dari satu baris CSV."""
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != cls.JUMLAH_KOLOM_CSV:
            raise BarisPendataanRusak(
                "Baris CSV PompaAir harus berisi kode, nama, "
                "tarif harian, dan debit."
            )

        kode, nama, tarif_teks, debit_teks = bagian
        tarif = cls.baca_rupiah(tarif_teks)

        try:
            debit = int(debit_teks.strip())
        except ValueError as penyebab:
            raise BarisPendataanRusak(
                "Debit pompa harus berupa angka."
            ) from penyebab

        return cls(kode.strip(), nama.strip(), tarif, debit)

    @property
    def debit(self) -> int:
        return self._debit

    def konsumsi_solar_harian(self) -> int:
        """Menghitung konsumsi solar berdasarkan debit pompa."""
        return (
            self._debit * self.LITER_PER_SERATUS_DEBIT
        ) // 100

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung biaya solar berdasarkan jumlah hari."""
        solar = (
            self.konsumsi_solar_harian()
            * self.HARGA_SOLAR_PER_LITER
        )
        return solar * jumlah_hari

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan pompa air."""
        return "Pastikan sumber air dan bahan bakar tersedia."

    def keterangan(self) -> str:
        """Menampilkan informasi khusus pompa air."""
        return (
            f"{super().keterangan()} | {self.debit} L/mnt "
            f"| {self.konsumsi_solar_harian()} L solar/hari"
        )
