
from src.model.pegawai import Pegawai


class PegawaiTetap(Pegawai):
    """Pegawai tetap dengan tunjangan tetap."""

    def __init__(self, nama: str, gaji_pokok: int, tunjangan_tetap: int) -> None:
        super().__init__(nama, gaji_pokok)

        if tunjangan_tetap < 0:
            raise ValueError("Tunjangan tidak boleh negatif")

        self._tunjangan_tetap = tunjangan_tetap

    @property
    def tunjangan_tetap(self) -> int:
        return self._tunjangan_tetap

    def hitung_penghasilan(self) -> int:
        return self.gaji + self.tunjangan_tetap
