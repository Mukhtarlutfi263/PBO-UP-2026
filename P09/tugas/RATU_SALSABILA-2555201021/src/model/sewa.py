
"""Model domain: transaksi penyewaan alat tani."""

from src.model.alat_tani import AlatTani
from src.model.baris_sewa import BarisSewa
from src.model.penyewa import Penyewa
from src.model.status_sewa import StatusSewa


class Sewa:
    """Mengelola penyewaan alat tani oleh seorang penyewa."""

    BATAS_ALAT_PER_SEWA = 10

    def __init__(self, nomor: str, penyewa: Penyewa) -> None:
        """Membuat transaksi dengan penyewa yang sudah tersedia."""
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
    def baris(self) -> tuple[BarisSewa, ...]:
        return tuple(self._baris)

    @property
    def status(self) -> StatusSewa:
        return self._status

    def ubah_status(self, status: StatusSewa) -> None:
        """Mengubah status selama transaksi masih boleh diubah."""
        if not self._status.boleh_diubah():
            raise ValueError(
                "Status sewa yang sudah selesai atau batal tidak dapat diubah."
            )
        self._status = status

    def tambah_alat(self, alat: AlatTani, jumlah_hari: int) -> None:
        """Menambahkan alat jika status sewa masih memungkinkan."""
        if not self._status.boleh_diubah():
            raise ValueError(
                "Alat tidak dapat ditambahkan karena sewa sudah selesai atau batal."
            )

        if len(self._baris) >= self.BATAS_ALAT_PER_SEWA:
            raise ValueError("Jumlah alat dalam sewa sudah mencapai batas.")

        if any(item.kode_alat == alat.kode for item in self._baris):
            raise ValueError("Alat yang sama tidak boleh ditambahkan dua kali.")

        self._baris.append(BarisSewa(alat, jumlah_hari))

    def total(self) -> int:
        return sum(item.subtotal() for item in self._baris)

    def nota(self) -> str:
        rincian = "\n".join(item.baris_nota() for item in self._baris)
        total = AlatTani.format_rupiah(self.total())
        return (
            f"Nomor sewa: {self._nomor}\n"
            f"Penyewa: {self._penyewa.identitas()}\n"
            f"Status: {self._status.value}\n"
            f"{rincian}\n"
            f"Total: {total}"
        )
