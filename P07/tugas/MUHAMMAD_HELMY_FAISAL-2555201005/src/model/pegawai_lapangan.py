from typing import Final
from src.model.pegawai import Pegawai


class PegawaiLapangan(Pegawai):
    """Pegawai lapangan Kabupaten Kampar dengan uang transportasi sesuai jarak tempuh."""

    TARIF_PER_KM: Final[int] = 2_000

    def __init__(self, nip: str, nama: str, gaji_pokok: int, jarak_km: int) -> None:
        super().__init__(nip, nama, gaji_pokok)
        if jarak_km < 0:
            raise ValueError(f"Jarak tidak boleh negatif, diterima {jarak_km}")
        self._jarak_km = jarak_km

    @property
    def jarak_km(self) -> int:
        return self._jarak_km

    def uang_transport_harian(self) -> int:
        return self._jarak_km * PegawaiLapangan.TARIF_PER_KM

    def hitung_penghasilan(self, jumlah_hari: int) -> int:
        dasar = super().hitung_penghasilan(jumlah_hari)
        return dasar + (self.uang_transport_harian() * jumlah_hari)