"""Model transaksi penyewaan alat pertanian."""

from collections.abc import Iterator
from contextlib import contextmanager
from enum import Enum

from src.model.alat_tani import AlatTani
from src.model.baris_sewa import BarisSewa
from src.model.galat import (
    AlatSudahAdaDalamSewa,
    BatasAlatTerlampaui,
    DataTidakValid,
    TransaksiTerkunci,
)
from src.model.penyewa import Penyewa


class StatusSewa(Enum):
    """Status yang dimiliki sebuah transaksi penyewaan."""

    DIPESAN = "dipesan"
    BERJALAN = "berjalan"
    SELESAI = "selesai"
    BATAL = "batal"

    def boleh_diubah(self) -> bool:
        """Memeriksa apakah transaksi masih boleh diubah."""
        return self in (StatusSewa.DIPESAN, StatusSewa.BERJALAN)


class Sewa:
    """Transaksi penyewaan milik seorang penyewa."""

    BATAS_ALAT_PER_SEWA = 10

    def __init__(self, nomor: str, penyewa: Penyewa) -> None:
        if not nomor.strip():
            raise DataTidakValid("nomor sewa tidak boleh kosong")

        self._nomor = nomor
        self._penyewa = penyewa
        self._baris: list[BarisSewa] = []
        self._status = StatusSewa.DIPESAN

    @property
    def status(self) -> StatusSewa:
        """Mengembalikan status transaksi."""
        return self._status

    def ubah_status(self, status: StatusSewa) -> None:
        """Mengubah status transaksi."""
        if not isinstance(status, StatusSewa):
            raise TypeError("status harus berupa anggota StatusSewa")
        self._status = status

    @property
    def baris(self) -> tuple[BarisSewa, ...]:
        """Mengembalikan baris sewa dalam bentuk tuple."""
        return tuple(self._baris)

    def tambah_alat(
        self, alat: AlatTani, jumlah_hari: int
    ) -> None:
        """Menambahkan alat ke dalam transaksi."""
        if not self._status.boleh_diubah():
            raise TransaksiTerkunci(
                "transaksi yang selesai atau batal tidak dapat diubah"
            )

        if len(self._baris) >= self.BATAS_ALAT_PER_SEWA:
            raise BatasAlatTerlampaui(
                "jumlah alat dalam satu transaksi tidak boleh lebih dari 10"
            )

        for baris in self._baris:
            if baris.kode_alat == alat.kode:
                raise AlatSudahAdaDalamSewa(
                    f"alat {alat.kode} sudah ada dalam transaksi ini"
                )

        self._baris.append(BarisSewa(alat, jumlah_hari))

    @contextmanager
    def transaksi(self) -> Iterator[Sewa]:
        """Mengembalikan keadaan transaksi jika terjadi kegagalan."""
        semula = list(self._baris)
        try:
            yield self
        except Exception:
            self._baris = semula
            raise

    def jumlah_alat(self) -> int:
        """Menghitung jumlah jenis alat dalam transaksi."""
        return len(self._baris)

    def total(self) -> int:
        """Menghitung total biaya penyewaan."""
        return sum(baris.subtotal() for baris in self._baris)

    def nota(self) -> str:
        """Membuat nota penyewaan."""
        judul = f"NOTA SEWA {self._nomor}"
        kepada = self._penyewa.identitas()
        garis = "-" * 68
        isi = "\n".join(
            baris.baris_nota() for baris in self._baris
        )
        total = AlatTani.format_rupiah(self.total())

        return (
            f"{judul}\n{kepada}\n{garis}\n{isi}\n{garis}\n"
            f"{'TOTAL':<47}{total:>21}"
        )
