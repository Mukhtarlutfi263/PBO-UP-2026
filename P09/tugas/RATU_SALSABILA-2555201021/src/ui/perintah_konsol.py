
"""Interpreter perintah konsol untuk daftar harga alat tani."""

from src.model.daftar_harga import DaftarHarga


class PerintahKonsol:
    """Menerjemahkan perintah pengguna menjadi informasi harga."""

    BANTUAN = (
        "Daftar perintah:\n"
        "bantuan             - Menampilkan bantuan\n"
        "daftar <hari>       - Menampilkan semua harga\n"
        "harga <kode> <hari> - Menampilkan harga satu alat\n"
        "termurah <hari>     - Menampilkan alat termurah"
    )

    def __init__(self, daftar: DaftarHarga) -> None:
        self._daftar = daftar

    def jalankan(self, perintah: str) -> str:
        """Menjalankan perintah berdasarkan bentuk masukan."""
        match perintah.strip().lower().split():
            case []:
                return "Perintah kosong. Ketik 'bantuan'."
            case ["bantuan"] | ["?"]:
                return self.BANTUAN
            case ["daftar", hari] if hari.isdigit():
                return self._daftar.tabel(int(hari))
            case ["harga", kode, hari] if hari.isdigit():
                return self._harga_satu_alat(kode, int(hari))
            case ["termurah", hari] if hari.isdigit():
                alat = self._daftar.termurah(int(hari))
                return f"Termurah untuk {hari} hari: {alat.nama}"
            case [perintah_pertama, *_]:
                return f"Perintah '{perintah_pertama}' tidak dikenal."

        return "Perintah tidak valid."

    def _harga_satu_alat(self, kode: str, jumlah_hari: int) -> str:
        """Menampilkan biaya sewa satu alat berdasarkan kode."""
        alat = self._daftar.cari_kode(kode)

        if alat is None:
            return f"Alat dengan kode '{kode.upper()}' tidak ditemukan."

        biaya = alat.biaya_sewa(jumlah_hari)
        return (
            f"Harga {alat.nama} ({alat.kode}) untuk "
            f"{jumlah_hari} hari: Rp{biaya:,}"
        )
