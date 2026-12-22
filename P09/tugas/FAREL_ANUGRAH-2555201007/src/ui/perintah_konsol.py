"""Interpreter perintah konsol untuk laporan pegawai."""

from src.model.penyusun_laporan import PenyusunLaporan


class PerintahKonsol:
    """Menjalankan laporan pegawai menggunakan match-case."""

    def __init__(self, laporan: PenyusunLaporan) -> None:
        self._laporan = laporan

    def _jalankan_operasi(
        self,
        operasi: str,
        argumen: list[str],
    ) -> str:
        """Menjalankan operasi laporan berdasarkan argumen."""
        match argumen:
            case []:
                hari = 22
            case [nilai] if nilai.isdigit():
                hari = int(nilai)
            case _:
                return f"Perintah tidak dikenal: {operasi}"

        match operasi:
            case "rekap":
                return str(self._laporan.rekap_penghasilan(hari))
            case "tertinggi":
                return str(self._laporan.tertinggi(hari))
            case "terendah":
                return str(self._laporan.terendah(hari))
            case "total":
                return str(self._laporan.total_penghasilan(hari))
            case _:
                return f"Perintah tidak dikenal: {operasi}"

    def jalankan(self, masukan: str) -> str:
        """Membaca dan menjalankan satu perintah."""
        bagian = masukan.strip().lower().split()

        match bagian:
            case []:
                hasil = "Perintah tidak boleh kosong."
            case ["bantuan"] | ["?"]:
                hasil = (
                    "Perintah: bantuan, rekap [hari], "
                    "tertinggi [hari], terendah [hari], total [hari]"
                )
            case ["rekap", *argumen]:
                hasil = self._jalankan_operasi("rekap", argumen)
            case ["tertinggi", *argumen]:
                hasil = self._jalankan_operasi("tertinggi", argumen)
            case ["terendah", *argumen]:
                hasil = self._jalankan_operasi("terendah", argumen)
            case ["total", *argumen]:
                hasil = self._jalankan_operasi("total", argumen)
            case [perintah_pertama, *_]:
                hasil = f"Perintah tidak dikenal: {perintah_pertama}"

        return hasil
