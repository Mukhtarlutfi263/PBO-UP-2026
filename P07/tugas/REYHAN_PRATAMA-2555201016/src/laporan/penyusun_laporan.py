
from collections.abc import Sequence
from typing import Protocol


class PegawaiPenghasil(Protocol):
    """Struktur objek yang dapat dihitung penghasilannya."""

    @property
    def nama(self) -> str:
        ...

    def hitung_penghasilan(self) -> int:
        ...


class PenyusunLaporan:
    """Mengolah laporan penghasilan berbagai jenis pegawai."""

    def __init__(self, daftar_pegawai: Sequence[PegawaiPenghasil]) -> None:
        if not daftar_pegawai:
            raise ValueError("Daftar pegawai tidak boleh kosong")

        self._daftar_pegawai = list(daftar_pegawai)

    @property
    def daftar_pegawai(self) -> list[PegawaiPenghasil]:
        return list(self._daftar_pegawai)

    def rekap_penghasilan(self) -> list[tuple[str, int]]:
        return [
            (pegawai.nama, pegawai.hitung_penghasilan())
            for pegawai in self._daftar_pegawai
        ]

    def penghasilan_tertinggi(self) -> tuple[str, int]:
        return max(self.rekap_penghasilan(), key=lambda data: data[1])

    def penghasilan_terendah(self) -> tuple[str, int]:
        return min(self.rekap_penghasilan(), key=lambda data: data[1])

    def total_penghasilan(self) -> int:
        return sum(
            penghasilan
            for _, penghasilan in self.rekap_penghasilan()
        )
