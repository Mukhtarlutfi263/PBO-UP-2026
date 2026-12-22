"""Model domain: transaksi penyewaan alat UPJA."""

from collections.abc import Iterator
from contextlib import contextmanager

from src.model.alat_tani import AlatTani
from src.model.baris_sewa import BarisSewa
from src.model.galat import (
    AlatSudahAdaDalamSewa,
    BatasAlatTerlampaui,
    DataTidakValid,
    TransaksiTerkunci,
)
from src.model.penyewa import Penyewa
from src.model.status_sewa import StatusSewa


class Sewa:
    """Satu transaksi penyewaan: seorang penyewa dan alat yang disewanya."""

    BATAS_ALAT_PER_SEWA: int = 10

    def __init__(self, nomor: str, penyewa: Penyewa) -> None:
        """Membuat transaksi penyewaan baru dengan status DIPESAN."""
        if not nomor.strip():
            raise DataTidakValid("nomor sewa tidak boleh kosong")
        self._nomor = nomor
        self._penyewa = penyewa  # asosiasi
        self._baris: list[BarisSewa] = []  # komposisi
        self._status: StatusSewa = StatusSewa.DIPESAN

    @property
    def status(self) -> StatusSewa:
        """Status transaksi penyewaan saat ini."""
        return self._status

    def ubah_status(self, status_baru: StatusSewa) -> None:
        """Mengubah status transaksi penyewaan."""
        if not self._status.boleh_diubah():
            raise TransaksiTerkunci(
                f"transaksi berstatus {self._status.value} tidak dapat diubah lagi"
            )
        self._status = status_baru

    @property
    def baris(self) -> tuple[BarisSewa, ...]:
        """Dikembalikan sebagai tuple agar tidak dapat diubah dari luar."""
        return tuple(self._baris)

    def tambah_alat(self, alat: AlatTani, jumlah_hari: int) -> None:
        """Menambahkan alat ke dalam transaksi jika status masih boleh diubah."""
        if not self._status.boleh_diubah():
            raise TransaksiTerkunci(
                f"transaksi berstatus {self._status.value} tidak dapat ditambah alat"
            )
        if len(self._baris) >= Sewa.BATAS_ALAT_PER_SEWA:
            raise BatasAlatTerlampaui(
                f"satu transaksi paling banyak {Sewa.BATAS_ALAT_PER_SEWA} alat"
            )
        for baris in self._baris:
            if baris.kode_alat == alat.kode:
                raise AlatSudahAdaDalamSewa(
                    f"alat {alat.kode} sudah ada dalam transaksi ini"
                )
        self._baris.append(BarisSewa(alat, jumlah_hari))

    @contextmanager
    def transaksi(self) -> Iterator["Sewa"]:
        """Menjamin transaksi tidak tertinggal setengah jadi bila gagal."""
        semula = list(self._baris)
        try:
            yield self
        except Exception:
            self._baris = semula
            raise

    def total(self) -> int:
        """Menjumlahkan seluruh subtotal baris."""
        return sum(baris.subtotal() for baris in self._baris)

    def nota(self) -> str:
        """Menyusun nota lengkap transaksi ini."""
        judul = f"NOTA SEWA {self._nomor}"
        kepada = self._penyewa.identitas()
        garis = "-" * 68
        isi = "\n".join(baris.baris_nota() for baris in self._baris)
        total = AlatTani.format_rupiah(self.total())
        return (
            f"{judul}\n{kepada}\n{garis}\n{isi}\n{garis}\n"
            f"{'TOTAL':<47}{total:>21}"
        )

    def jumlah_alat(self) -> int:
        """Mengembalikan jumlah jenis alat dalam transaksi."""
        return len(self._baris)