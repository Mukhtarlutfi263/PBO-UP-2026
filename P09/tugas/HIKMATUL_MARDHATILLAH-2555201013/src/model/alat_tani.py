"""Model domain: alat yang disewakan UPJA."""

from abc import ABC, abstractmethod
from typing import Final


class AlatTani(ABC):
    """Satu unit alat pertanian beserta tarif hariannya."""

    TARIF_MINIMUM: Final[int] = 10_000
    TARIF_MAKSIMUM: Final[int] = 5_000_000
    PERSEN_DENDA_HARIAN: Final[int] = 10
    PEMISAH_BARIS: Final[str] = ";"
    JUMLAH_BAGIAN_BARIS = 3
    _jumlah_terdaftar: int = 0

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
    ) -> None:
        if not kode.strip():
            raise ValueError("kode alat tidak boleh kosong")

        self._kode = kode
        self._nama = nama
        self._tarif_harian = 0
        self.tarif_harian = tarif_harian
        AlatTani._jumlah_terdaftar += 1

    @property
    def kode(self) -> str:
        """Kode alat. Tidak dapat diubah setelah alat dibuat."""
        return self._kode

    @property
    def nama(self) -> str:
        """Nama alat. Tidak dapat diubah setelah alat dibuat."""
        return self._nama

    @property
    def tarif_harian(self) -> int:
        """Tarif sewa per hari dalam rupiah."""
        return self._tarif_harian

    @tarif_harian.setter
    def tarif_harian(self, nilai: int) -> None:
        if not AlatTani.tarif_wajar(nilai):
            raise ValueError(
                f"tarif harus antara "
                f"{AlatTani.format_rupiah(AlatTani.TARIF_MINIMUM)} dan "
                f"{AlatTani.format_rupiah(AlatTani.TARIF_MAKSIMUM)}, "
                f"diterima {nilai}"
            )
        self._tarif_harian = nilai

    @staticmethod
    def tarif_wajar(nilai: int) -> bool:
        """Memeriksa kewajaran tarif."""
        return AlatTani.TARIF_MINIMUM <= nilai <= AlatTani.TARIF_MAKSIMUM

    @staticmethod
    def format_rupiah(nilai: int) -> str:
        """Mengubah angka menjadi format rupiah."""
        return "Rp" + f"{nilai:,}".replace(",", ".")

    @classmethod
    def jumlah_terdaftar(cls) -> int:
        """Mengembalikan jumlah alat yang terdaftar."""
        return cls._jumlah_terdaftar

    @classmethod
    def dari_baris_csv(cls, baris: str) -> AlatTani:
        """Membuat alat dari satu baris pendataan."""
        bagian = baris.strip().split(cls.PEMISAH_BARIS)
        if len(bagian) != cls.JUMLAH_BAGIAN_BARIS:
            raise ValueError(
                f"baris harus berisi {cls.JUMLAH_BAGIAN_BARIS} bagian, "
                f"diterima {len(bagian)}: '{baris}'"
            )
        kode, nama, tarif = bagian
        if not tarif.strip().isdigit():
            raise ValueError(f"tarif harus berupa angka, diterima '{tarif}'")
        return cls(kode.strip(), nama.strip(), int(tarif))

    def hari_ditagih(self, jumlah_hari: int) -> int:
        """Menentukan jumlah hari yang dikenakan biaya sewa."""
        return jumlah_hari

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung tarif dasar dan biaya tambahan selama masa sewa."""
        hari = self.hari_ditagih(jumlah_hari)
        return self._tarif_harian * hari + self.biaya_tambahan(hari)

    def denda_keterlambatan(self, hari_terlambat: int) -> int:
        """Menghitung denda keterlambatan pengembalian alat."""
        if hari_terlambat < 0:
            raise ValueError(
                f"hari terlambat tidak boleh minus, diterima {hari_terlambat}"
            )
        per_hari = (
            self._tarif_harian * AlatTani.PERSEN_DENDA_HARIAN // 100
        )
        return per_hari * hari_terlambat

    def keterangan(self) -> str:
        """Mengembalikan baris keterangan alat untuk daftar sewa."""
        rupiah = f"{self._tarif_harian:,}".replace(",", ".")
        return f"[{self._kode}] {self._nama} — Rp{rupiah}/hari"

    def __str__(self) -> str:
        return f"{self._kode} - {self._nama}"

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"kode={self._kode!r}, nama={self._nama!r}, "
            f"tarif_harian={self._tarif_harian!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, AlatTani):
            return NotImplemented
        return self._kode == other._kode

    def __hash__(self) -> int:
        return hash(self._kode)


    @abstractmethod
    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Biaya di luar tarif dasar, khas bagi tiap jenis alat."""

    @abstractmethod
    def syarat_pemakaian(self) -> str:
        """Syarat yang harus dipenuhi penyewa sebelum alat diserahkan."""
