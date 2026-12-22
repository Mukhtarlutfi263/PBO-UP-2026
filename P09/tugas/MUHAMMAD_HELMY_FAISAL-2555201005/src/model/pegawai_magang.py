from typing import Final
from src.model.pegawai import Pegawai


class PegawaiMagang(Pegawai):
    """Pegawai magang dengan batas maksimal hari dibayar per bulan."""

    MAKSIMAL_HARI_DIBAYAR: Final[int] = 20

    def __init__(self, nip: str, nama: str, gaji_pokok: int, asal_kampus: str) -> None:
        super().__init__(nip, nama, gaji_pokok)
        if not asal_kampus.strip():
            raise ValueError("Asal kampus tidak boleh kosong")
        self._asal_kampus = asal_kampus

    @property
    def asal_kampus(self) -> str:
        return self._asal_kampus

    def hari_dibayar(self, jumlah_hari: int) -> int:
        if jumlah_hari <= 0:
            raise ValueError(f"Jumlah hari harus lebih dari nol, diterima {jumlah_hari}")
        return min(jumlah_hari, PegawaiMagang.MAKSIMAL_HARI_DIBAYAR)

    def hitung_penghasilan(self, jumlah_hari: int) -> int:
        return super().hitung_penghasilan(self.hari_dibayar(jumlah_hari))