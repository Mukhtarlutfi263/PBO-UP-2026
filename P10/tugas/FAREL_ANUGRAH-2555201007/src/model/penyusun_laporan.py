"""Penyusun laporan penghasilan seluruh jenis pegawai."""

from src.model.galat import DataTidakValid
from src.model.pegawai import Pegawai


class PenyusunLaporan:
    """Menyusun laporan dengan memanfaatkan polimorfisme pegawai."""

    def __init__(self, pegawai: list[Pegawai]) -> None:
        if not pegawai:
            raise DataTidakValid("daftar pegawai tidak boleh kosong")

        self._pegawai = list(pegawai)

    def rekap_penghasilan(
        self,
        hari_kerja: int = 22,
    ) -> list[tuple[str, int]]:
        """Menghasilkan rekap nama dan penghasilan pegawai."""
        return [
            (pegawai.nama, pegawai.hitung_penghasilan(hari_kerja))
            for pegawai in self._pegawai
        ]

    def tertinggi(self, hari_kerja: int = 22) -> Pegawai:
        """Mengembalikan pegawai dengan penghasilan tertinggi."""
        return max(
            self._pegawai,
            key=lambda pegawai: pegawai.hitung_penghasilan(hari_kerja),
        )

    def terendah(self, hari_kerja: int = 22) -> Pegawai:
        """Mengembalikan pegawai dengan penghasilan terendah."""
        return min(
            self._pegawai,
            key=lambda pegawai: pegawai.hitung_penghasilan(hari_kerja),
        )

    def total_penghasilan(self, hari_kerja: int = 22) -> int:
        """Menjumlahkan penghasilan seluruh pegawai."""
        return sum(
            pegawai.hitung_penghasilan(hari_kerja)
            for pegawai in self._pegawai
        )
