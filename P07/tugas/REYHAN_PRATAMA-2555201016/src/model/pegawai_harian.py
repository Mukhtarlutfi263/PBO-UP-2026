
from src.model.pegawai import Pegawai


class PegawaiHarian(Pegawai):
    """Pegawai yang dibayar berdasarkan jumlah hari kerja."""

    def __init__(self, nama: str, upah_per_hari: int, jumlah_hari: int) -> None:
        super().__init__(nama, upah_per_hari)

        if jumlah_hari < 0:
            raise ValueError("Jumlah hari tidak boleh negatif")

        self._jumlah_hari = jumlah_hari

    @property
    def jumlah_hari(self) -> int:
        return self._jumlah_hari

    def hitung_penghasilan(self) -> int:
        return self.gaji * self.jumlah_hari
