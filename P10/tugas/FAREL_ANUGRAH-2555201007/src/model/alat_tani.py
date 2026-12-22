"""Model abstrak domain alat pertanian."""

from abc import ABC, abstractmethod
from typing import Final

from src.model.galat import (
    BarisPendataanRusak,
    DataTidakValid,
    HariTidakValid,
    TarifTidakValid,
)


class AlatTani(ABC):
    """Kelas induk abstrak untuk seluruh alat pertanian."""

    TARIF_MINIMUM: Final[int] = 10_000
    TARIF_MAKSIMUM: Final[int] = 5_000_000
    PERSEN_DENDA_HARIAN: Final[int] = 10
    PEMISAH_BARIS: Final[str] = ";"
    JUMLAH_KOLOM_BARIS: Final[int] = 3

    _jumlah_terdaftar: int = 0

    def __init__(self, kode: str, nama: str, tarif_harian: int) -> None:
        if not kode.strip():
            raise DataTidakValid("kode alat tidak boleh kosong")

        self._kode = kode
        self._nama = nama
        self._tarif_harian = 0
        self.tarif_harian = tarif_harian

        AlatTani._jumlah_terdaftar += 1

    @property
    def kode(self) -> str:
        """Kode alat yang tidak dapat diubah setelah dibuat."""
        return self._kode

    @property
    def nama(self) -> str:
        """Nama alat yang tidak dapat diubah setelah dibuat."""
        return self._nama

    @property
    def tarif_harian(self) -> int:
        """Tarif sewa per hari dalam rupiah."""
        return self._tarif_harian

    @tarif_harian.setter
    def tarif_harian(self, nilai: int) -> None:
        if not AlatTani.tarif_wajar(nilai):
            raise TarifTidakValid(
                "tarif harus antara "
                f"{AlatTani.format_rupiah(AlatTani.TARIF_MINIMUM)} "
                "dan "
                f"{AlatTani.format_rupiah(AlatTani.TARIF_MAKSIMUM)}, "
                f"diterima {AlatTani.format_rupiah(nilai)}"
            )
        self._tarif_harian = nilai

    @staticmethod
    def tarif_wajar(nilai: int) -> bool:
        """Memeriksa apakah tarif berada dalam batas yang ditentukan."""
        return AlatTani.TARIF_MINIMUM <= nilai <= AlatTani.TARIF_MAKSIMUM

    @staticmethod
    def format_rupiah(nilai: int) -> str:
        """Mengubah angka menjadi format mata uang rupiah."""
        return f"Rp{nilai:,}".replace(",", ".")

    @staticmethod
    def baca_rupiah(teks: str) -> int:
        """Mengubah teks rupiah menjadi bilangan bulat."""
        bersih = (
            teks.strip()
            .replace("Rp", "")
            .replace(".", "")
            .replace(" ", "")
        )
        try:
            return int(bersih)
        except ValueError as penyebab:
            raise TarifTidakValid(
                f"format rupiah tidak valid: {teks!r}"
            ) from penyebab

    @classmethod
    def jumlah_terdaftar(cls) -> int:
        """Mengembalikan jumlah alat yang telah didaftarkan."""
        return cls._jumlah_terdaftar

    @classmethod
    def dari_baris_csv(cls, baris: str) -> AlatTani:
        """Membuat objek alat dari baris CSV sederhana."""
        bagian = baris.split(cls.PEMISAH_BARIS)

        if len(bagian) != cls.JUMLAH_KOLOM_BARIS:
            raise BarisPendataanRusak(
                "baris CSV harus memiliki 3 bagian: kode;nama;tarif"
            )

        kode, nama, tarif = (item.strip() for item in bagian)

        try:
            nilai_tarif = int(tarif)
        except ValueError as penyebab:
            raise TarifTidakValid(
                "tarif harus berupa angka bulat"
            ) from penyebab

        return cls(kode, nama, nilai_tarif)

    def hari_ditagih(self, jumlah_hari: int) -> int:
        """Memvalidasi dan mengembalikan jumlah hari sewa."""
        if jumlah_hari <= 0:
            raise HariTidakValid(
                "jumlah hari sewa harus lebih dari nol"
            )
        return jumlah_hari

    @abstractmethod
    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung biaya tambahan sesuai jenis alat."""
        raise NotImplementedError

    @abstractmethod
    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan alat."""
        raise NotImplementedError

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya sewa beserta biaya tambahannya."""
        hari = self.hari_ditagih(jumlah_hari)
        return self._tarif_harian * hari + self.biaya_tambahan(hari)

    def denda_keterlambatan(self, hari_terlambat: int) -> int:
        """Menghitung denda sebesar 10 persen per hari keterlambatan."""
        if hari_terlambat < 0:
            raise HariTidakValid(
                "hari terlambat tidak boleh negatif"
            )

        denda_per_hari = (
            self._tarif_harian * self.PERSEN_DENDA_HARIAN // 100
        )
        return denda_per_hari * hari_terlambat

    def keterangan(self) -> str:
        """Mengembalikan keterangan alat dan tarif sewanya."""
        return (
            f"[{self._kode}] {self._nama} — "
            f"{self.format_rupiah(self._tarif_harian)}/hari"
        )

    def __str__(self) -> str:
        """Mengembalikan informasi alat untuk ditampilkan."""
        return self.keterangan()

    def __repr__(self) -> str:
        """Mengembalikan representasi objek yang jelas."""
        return (
            f"{type(self).__name__}("
            f"kode={self._kode!r}, "
            f"nama={self._nama!r}, "
            f"tarif_harian={self._tarif_harian!r})"
        )

    def __eq__(self, lain: object) -> bool:
        """Membandingkan dua alat berdasarkan kode unik."""
        if not isinstance(lain, AlatTani):
            return NotImplemented
        return self._kode == lain._kode

    def __hash__(self) -> int:
        """Menghasilkan hash berdasarkan kode unik alat."""
        return hash(self._kode)
