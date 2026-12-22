"""Model domain: alat yang disewakan UPJA."""

from abc import ABC, abstractmethod
from typing import Final, Self

from src.model.galat import (
    BarisPendataanRusak,
    DataTidakValid,
    HariTidakValid,
    TarifTidakValid,
)


class AlatTani(ABC):
    """Satu unit alat pertanian beserta tarif hariannya."""

    TARIF_MINIMUM: Final[int] = 10_000
    TARIF_MAKSIMUM: Final[int] = 5_000_000
    PERSEN_DENDA_HARIAN: Final[int] = 10
    PEMISAH_BARIS: Final[str] = ";"
    JUMLAH_BAGIAN_CSV: Final[int] = 3
    _jumlah_terdaftar: int = 0

    def __init__(self, kode: str, nama: str, tarif_harian: int) -> None:
        if not kode.strip():
            raise DataTidakValid("Kode alat tidak boleh kosong.")
        if not nama.strip():
            raise DataTidakValid("Nama alat tidak boleh kosong.")

        self._kode = kode.strip()
        self._nama = nama.strip()
        self._tarif_harian = 0
        self.tarif_harian = tarif_harian

        AlatTani._jumlah_terdaftar += 1

    @staticmethod
    def tarif_wajar(nilai: int) -> bool:
        """Memeriksa apakah tarif berada dalam batas yang ditentukan."""
        return (
            isinstance(nilai, int)
            and not isinstance(nilai, bool)
            and AlatTani.TARIF_MINIMUM <= nilai <= AlatTani.TARIF_MAKSIMUM
        )

    @staticmethod
    def format_rupiah(nilai: int) -> str:
        """Mengubah angka menjadi format mata uang rupiah."""
        return "Rp" + f"{nilai:,}".replace(",", ".")

    @staticmethod
    def baca_rupiah(teks: str) -> int:
        """Mengubah teks rupiah menjadi bilangan bulat."""
        try:
            nilai = teks.strip().replace("Rp", "").replace("rp", "")
            nilai = nilai.replace(".", "").replace(" ", "")
            return int(nilai)
        except ValueError as penyebab:
            raise TarifTidakValid(
                f"Format tarif tidak valid: {teks!r}."
            ) from penyebab

    @classmethod
    def jumlah_terdaftar(cls) -> int:
        """Mengembalikan jumlah objek AlatTani yang telah dibuat."""
        return cls._jumlah_terdaftar

    @classmethod
    def dari_baris_csv(cls, baris: str) -> Self:
        """Membuat objek alat dari satu baris data CSV."""
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != cls.JUMLAH_BAGIAN_CSV:
            raise BarisPendataanRusak(
                "Baris CSV harus berisi kode, nama, dan tarif harian."
            )

        kode, nama, tarif_teks = bagian
        tarif = cls.baca_rupiah(tarif_teks)

        return cls(kode.strip(), nama.strip(), tarif)

    @property
    def kode(self) -> str:
        return self._kode

    @property
    def nama(self) -> str:
        return self._nama

    @property
    def tarif_harian(self) -> int:
        return self._tarif_harian

    @tarif_harian.setter
    def tarif_harian(self, nilai: int) -> None:
        if not self.tarif_wajar(nilai):
            raise TarifTidakValid(
                "Tarif harus antara "
                f"{self.format_rupiah(self.TARIF_MINIMUM)} dan "
                f"{self.format_rupiah(self.TARIF_MAKSIMUM)}."
            )

        self._tarif_harian = nilai

    def hari_ditagih(self, jumlah_hari: int) -> int:
        """Mengembalikan jumlah hari yang digunakan untuk perhitungan."""
        if not isinstance(jumlah_hari, int) or isinstance(jumlah_hari, bool):
            raise TypeError("Jumlah hari harus berupa bilangan bulat.")
        if jumlah_hari < 0:
            raise HariTidakValid("Jumlah hari tidak boleh negatif.")

        return jumlah_hari

    @abstractmethod
    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung biaya tambahan sesuai jenis alat."""

    @abstractmethod
    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan alat."""

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung tarif dasar dan biaya tambahan penyewaan."""
        hari = self.hari_ditagih(jumlah_hari)
        return self._tarif_harian * hari + self.biaya_tambahan(hari)

    def denda_keterlambatan(self, hari_terlambat: int) -> int:
        """Menghitung denda berdasarkan jumlah hari keterlambatan."""
        if (
            not isinstance(hari_terlambat, int)
            or isinstance(hari_terlambat, bool)
        ):
            raise TypeError("Hari keterlambatan harus berupa bilangan bulat.")
        if hari_terlambat < 0:
            raise HariTidakValid("Hari keterlambatan tidak boleh negatif.")

        denda_per_hari = (
            self._tarif_harian * self.PERSEN_DENDA_HARIAN // 100
        )
        return denda_per_hari * hari_terlambat

    def keterangan(self) -> str:
        """Mengembalikan keterangan alat untuk daftar sewa."""
        return (
            f"[{self.kode}] {self.nama} — "
            f"{self.format_rupiah(self.tarif_harian)}/hari"
        )

    def __str__(self) -> str:
        return self.keterangan()

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}("
            f"kode={self.kode!r}, nama={self.nama!r}, "
            f"tarif_harian={self.tarif_harian!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, AlatTani):
            return NotImplemented
        return self.kode == other.kode

    def __hash__(self) -> int:
        return hash(self.kode)
