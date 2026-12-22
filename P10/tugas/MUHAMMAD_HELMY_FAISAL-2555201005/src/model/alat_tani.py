"""Model domain: alat yang disewakan UPJA."""

from abc import ABC, abstractmethod
from typing import Final

from src.model.galat import (
    BarisPendataanRusak,
    DataTidakValid,
    HariTidakValid,
    TarifTidakValid,
)


class AlatTani(ABC):
    """Satu unit alat pertanian beserta tarif hariannya."""

    # Konstanta aturan usaha UPJA
    TARIF_MINIMUM: Final[int] = 10_000
    TARIF_MAKSIMUM: Final[int] = 5_000_000
    PERSEN_DENDA_HARIAN: Final[int] = 10
    PEMISAH_BARIS: Final[str] = ";"

    # Atribut kelas untuk menghitung jumlah alat
    _jumlah_terdaftar: int = 0

    def __init__(self, kode: str, nama: str, tarif_harian: int) -> None:
        """Membuat objek alat tani."""
        if not kode.strip():
            raise DataTidakValid("kode alat tidak boleh kosong")

        if not nama.strip():
            raise DataTidakValid("nama alat tidak boleh kosong")

        self._kode = kode.strip()
        self._nama = nama.strip()
        self._tarif_harian = 0

        self.tarif_harian = tarif_harian

        AlatTani._jumlah_terdaftar += 1

    def hari_ditagih(self, jumlah_hari: int) -> int:
        """Menghitung jumlah hari sewa yang ditagihkan."""
        if jumlah_hari < 0:
            raise HariTidakValid("jumlah hari tidak boleh minus")

        return jumlah_hari

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya sewa berdasarkan jumlah hari."""
        hari = self.hari_ditagih(jumlah_hari)
        return self._tarif_harian * hari + self.biaya_tambahan(hari)

    @abstractmethod
    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Biaya di luar tarif dasar, khas bagi tiap jenis alat."""

    @abstractmethod
    def syarat_pemakaian(self) -> str:
        """Syarat yang harus dipenuhi penyewa sebelum alat diserahkan."""

    def keterangan(self) -> str:
        """Mengembalikan keterangan alat untuk daftar sewa."""
        rupiah = f"{self._tarif_harian:,}".replace(",", ".")
        return f"[{self._kode}] {self._nama} — Rp{rupiah}/hari"

    @property
    def kode(self) -> str:
        """Kode alat yang tidak dapat diubah melalui property."""
        return self._kode

    @property
    def nama(self) -> str:
        """Nama alat yang tidak dapat diubah melalui property."""
        return self._nama

    @property
    def tarif_harian(self) -> int:
        """Tarif sewa alat per hari."""
        return self._tarif_harian

    @tarif_harian.setter
    def tarif_harian(self, nilai: int) -> None:
        """Mengatur tarif dengan validasi."""
        if not AlatTani.tarif_wajar(nilai):
            raise TarifTidakValid(
                "tarif harus antara "
                f"{AlatTani.format_rupiah(AlatTani.TARIF_MINIMUM)} dan "
                f"{AlatTani.format_rupiah(AlatTani.TARIF_MAKSIMUM)}, "
                f"diterima {nilai}"
            )

        self._tarif_harian = nilai

    @staticmethod
    def tarif_wajar(nilai: int) -> bool:
        """Memeriksa kewajaran tarif tanpa membuat objek."""
        return (
            isinstance(nilai, int)
            and not isinstance(nilai, bool)
            and AlatTani.TARIF_MINIMUM <= nilai <= AlatTani.TARIF_MAKSIMUM
        )

    @staticmethod
    def format_rupiah(nilai: int) -> str:
        """Mengubah angka menjadi format rupiah Indonesia."""
        return "Rp" + f"{nilai:,}".replace(",", ".")

    @staticmethod
    def baca_rupiah(teks: str) -> int:
        """Membaca tulisan rupiah bergaya Indonesia menjadi bilangan bulat."""
        bersih = teks.strip().replace("Rp", "").replace(".", "").replace(" ", "")
        try:
            return int(bersih)
        except ValueError as penyebab:
            raise TarifTidakValid(
                f"tarif tidak dapat dibaca dari '{teks}'"
            ) from penyebab

    @classmethod
    def jumlah_terdaftar(cls) -> int:
        """Mengembalikan jumlah alat yang sudah dibuat."""
        return AlatTani._jumlah_terdaftar

    @classmethod
    def dari_baris_csv(cls, baris: str) -> "AlatTani":
        """Membuat objek alat dari satu baris pendataan."""
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != 3:
            raise BarisPendataanRusak(
                f"baris harus berisi 3 bagian, "
                f"diterima {len(bagian)}: '{baris}'"
            )

        kode, nama, tarif = bagian

        if not tarif.strip().isdigit():
            raise TarifTidakValid(
                f"tarif harus berupa angka, diterima '{tarif}'"
            )

        return cls(
            kode.strip(),
            nama.strip(),
            int(tarif.strip()),
        )

    def denda_keterlambatan(self, hari_terlambat: int) -> int:
        """Menghitung denda keterlambatan pengembalian alat."""
        if hari_terlambat < 0:
            raise HariTidakValid(
                "hari terlambat tidak boleh minus, "
                f"diterima {hari_terlambat}"
            )

        denda_per_hari = (
            self._tarif_harian
            * AlatTani.PERSEN_DENDA_HARIAN
            // 100
        )

        return denda_per_hari * hari_terlambat

    def __str__(self) -> str:
        """Representasi alat yang mudah dibaca."""
        return self.keterangan()

    def __repr__(self) -> str:
        """Representasi teknis objek alat."""
        return (
            f"{type(self).__name__}("
            f"kode={self._kode!r}, "
            f"nama={self._nama!r}, "
            f"tarif_harian={self._tarif_harian!r})"
        )

    def __eq__(self, other: object) -> bool:
        """Dua alat dianggap sama jika kode alatnya sama."""
        if not isinstance(other, AlatTani):
            return NotImplemented

        return self._kode == other._kode

    def __hash__(self) -> int:
        """Hash objek berdasarkan kode alat."""
        return hash(self._kode)