"""Model transaksi penyewaan alat pertanian."""

from src.model.sewaan import Sewaan
from src.model.status_sewa import StatusSewa


class Sewa:
    """Mewakili transaksi penyewaan alat pertanian."""

    def __init__(self, kode: str) -> None:
        if not kode.strip():
            raise ValueError("Kode sewa tidak boleh kosong")

        self._kode = kode
        self._status = StatusSewa.DIPESAN
        self._daftar_alat: list[tuple[Sewaan, int]] = []

    @property
    def kode(self) -> str:
        return self._kode

    @property
    def status(self) -> StatusSewa:
        return self._status

    def ubah_status(self, status: StatusSewa) -> None:
        if not isinstance(status, StatusSewa):
            raise TypeError("Status harus menggunakan StatusSewa")

        self._status = status

    def tambah_alat(self, alat: Sewaan, jumlah_hari: int) -> None:
        if not self._status.boleh_diubah():
            raise ValueError(
                f"transaksi berstatus {self._status.value} "
                "tidak dapat ditambah alat"
            )

        if jumlah_hari <= 0:
            raise ValueError("Jumlah hari sewa minimal 1")

        self._daftar_alat.append((alat, jumlah_hari))

    @property
    def jumlah_alat(self) -> int:
        return len(self._daftar_alat)

    def total_biaya(self) -> int:
        return sum(
            alat.biaya_sewa(jumlah_hari)
            for alat, jumlah_hari in self._daftar_alat
        )
