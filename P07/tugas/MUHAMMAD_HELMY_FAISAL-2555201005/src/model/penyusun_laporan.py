from src.format_laporan import format_nilai
from src.model.pegawai import Pegawai


class PenyusunLaporan:
    """Menyusun laporan penghasilan seluruh pegawai secara polimorfik."""

    def __init__(self, pegawai: list[Pegawai]) -> None:
        if not pegawai:
            raise ValueError("Daftar pegawai tidak boleh kosong")
        self._pegawai: list[Pegawai] = list(pegawai)

    @property
    def jumlah_pegawai(self) -> int:
        return len(self._pegawai)

    def rekap_penghasilan(self, jumlah_hari: int) -> list[tuple[str, int]]:
        return [
            (item.nama, item.hitung_penghasilan(jumlah_hari))
            for item in self._pegawai
        ]

    def tertinggi(self, jumlah_hari: int) -> Pegawai:
        return max(
            self._pegawai,
            key=lambda item: item.hitung_penghasilan(jumlah_hari),
        )

    def terendah(self, jumlah_hari: int) -> Pegawai:
        return min(
            self._pegawai,
            key=lambda item: item.hitung_penghasilan(jumlah_hari),
        )

    def total_penghasilan(self, jumlah_hari: int) -> int:
        return sum(
            item.hitung_penghasilan(jumlah_hari)
            for item in self._pegawai
        )

    def cari_pegawai(self, nip: str) -> Pegawai | None:
        for item in self._pegawai:
            if item.nip.upper() == nip.upper():
                return item
        return None

    def tabel_rekap(self, jumlah_hari: int) -> str:
        baris = [
            f"- [{item.nip}] {item.nama}: {format_nilai(item.hitung_penghasilan(jumlah_hari))}"
            for item in self._pegawai
        ]
        return "\n".join(baris)