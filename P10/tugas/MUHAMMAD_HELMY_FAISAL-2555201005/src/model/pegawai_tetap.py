from typing import Final
from src.model.pegawai import Pegawai


class PegawaiTetap(Pegawai):
    """Pegawai tetap dengan tambahan tunjangan jabatan tetap."""

    TUNJANGAN_JABATAN: Final[int] = 500_000

    def __init__(self, nip: str, nama: str, gaji_pokok: int, golongan: str) -> None:
        super().__init__(nip, nama, gaji_pokok)
        if not golongan.strip():
            raise ValueError("Golongan tidak boleh kosong")
        self._golongan = golongan

    @property
    def golongan(self) -> str:
        return self._golongan

    def hitung_penghasilan(self, jumlah_hari: int) -> int:
        dasar = super().hitung_penghasilan(jumlah_hari)
        return dasar + PegawaiTetap.TUNJANGAN_JABATAN