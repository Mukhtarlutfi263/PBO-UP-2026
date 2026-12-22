
from src.model.pegawai import Pegawai


class PegawaiKontrak(Pegawai):
    """Pegawai yang menerima tambahan tunjangan kontrak."""

    def __init__(self, nama: str, gaji_pokok: int, tunjangan: int) -> None:
        super().__init__(nama, gaji_pokok)

        if tunjangan < 0:
            raise ValueError("Tunjangan tidak boleh negatif")

        self._tunjangan = tunjangan

    @property
    def tunjangan(self) -> int:
        return self._tunjangan

    def hitung_penghasilan(self) -> int:
        return self.gaji + self.tunjangan
