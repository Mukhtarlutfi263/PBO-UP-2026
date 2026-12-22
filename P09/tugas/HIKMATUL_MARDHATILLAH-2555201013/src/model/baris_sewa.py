"""Model domain: satu baris alat dalam transaksi penyewaan."""

from src.model.sewaan import Sewaan


class BarisSewa:
    """Menyimpan detail sewaan dalam suatu transaksi."""

    def __init__(self, alat: Sewaan, jumlah_hari: int) -> None:
        if jumlah_hari <= 0:
            raise ValueError("jumlah hari harus lebih dari 0")

        self._alat = alat
        self._kode_alat = alat.kode
        self._nama_alat = alat.nama
        self._jumlah_hari = jumlah_hari

    @property
    def alat(self) -> Sewaan:
        """Mengembalikan objek yang disewa."""
        return self._alat

    @property
    def kode_alat(self) -> str:
        """Mengembalikan kode alat."""
        return self._kode_alat

    @property
    def nama_alat(self) -> str:
        """Mengembalikan nama alat."""
        return self._nama_alat

    @property
    def jumlah_hari(self) -> int:
        """Mengembalikan lama penyewaan."""
        return self._jumlah_hari

    def subtotal(self) -> int:
        """Menghitung biaya sewa sesuai kontrak Sewaan."""
        return self._alat.biaya_sewa(self._jumlah_hari)

    def baris_nota(self) -> str:
        """Menyusun rincian satu baris pada nota sewa."""
        subtotal = self.subtotal()
        rupiah = "Rp" + f"{subtotal:,}".replace(",", ".")
        return (
            f"{self._nama_alat:<30} "
            f"{self._jumlah_hari:>2} hr = {rupiah:>12}"
        )
