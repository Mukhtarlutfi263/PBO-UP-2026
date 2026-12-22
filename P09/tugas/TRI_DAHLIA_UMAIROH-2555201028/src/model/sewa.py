"""Model transaksi penyewaan alat pertanian."""

from src.format_nilai import sebagai_teks
from src.model.baris_sewa import BarisSewa
from src.model.penyewa import Penyewa
from src.model.sewaan import Sewaan
from src.model.status_sewa import StatusSewa


class Sewa:
    """Mengelola transaksi penyewaan."""

    BATAS_ALAT_PER_SEWA = 10

    def __init__(self, nomor: str, penyewa: Penyewa) -> None:
        if not nomor.strip():
           raise ValueError("Nomor sewa tidak boleh kosong.")

        self._nomor = nomor
        self._penyewa = penyewa
        self._baris: list[BarisSewa] = []
        self._status = StatusSewa.DIPESAN

    @property
    def nomor(self) -> str:
        return self._nomor

    @property
    def penyewa(self) -> Penyewa:
        return self._penyewa

    @property
    def baris(self) -> list[BarisSewa]:
        return list(self._baris)

    @property
    def status(self) -> StatusSewa:
        return self._status

    def ubah_status(self, status_baru: StatusSewa) -> None:
        """Mengubah status selama transaksi masih dapat diubah."""
        if not isinstance(status_baru, StatusSewa):
            raise TypeError("Status harus berupa anggota StatusSewa.")

        if not self._status.boleh_diubah():
            raise ValueError(
                "Status transaksi sudah final dan tidak dapat diubah."
            )

        self._status = status_baru

    def tambah_alat(self, alat: Sewaan, jumlah_hari: int) -> None:
        """Menambahkan objek sewaan ke transaksi."""
        if self._status is StatusSewa.SELESAI:
            raise ValueError(
                "Transaksi yang sudah selesai tidak dapat ditambah."
            )

        if self._status is StatusSewa.BATAL:
            raise ValueError(
                "Transaksi yang dibatalkan tidak dapat ditambah."
            )

        if len(self._baris) >= self.BATAS_ALAT_PER_SEWA:
            raise ValueError("Jumlah alat dalam transaksi sudah mencapai batas.")

        for baris in self._baris:
            if baris.kode_alat == alat.kode:
                raise ValueError(
                    f"Alat dengan kode {alat.kode} sudah ada dalam transaksi."
                )

        self._baris.append(BarisSewa(alat, jumlah_hari))

    def total(self) -> int:
        """Menghitung total biaya transaksi."""
        return sum(baris.subtotal() for baris in self._baris)

    def nota(self) -> str:
        """Menyusun nota transaksi."""
        rincian = "\n".join(
            baris.baris_nota() for baris in self._baris
        )
        return (
            f"Nomor Sewa : {self._nomor}\n"
            f"Penyewa    : {self._penyewa.nama}\n"
            f"Status     : {self._status.value}\n"
            f"{rincian}\n"
            f"Total      : {sebagai_teks(self.total())}"
        )
