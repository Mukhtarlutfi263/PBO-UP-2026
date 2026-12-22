"""Menerjemahkan perintah untuk melihat harga sewa alat."""

from src.model.alat_tani import AlatTani
from src.model.daftar_harga import DaftarHarga


class PerintahKonsol:
    """Menangani perintah konsol menggunakan match."""

    BANTUAN = (
        "Perintah tersedia:\n"
        "  bantuan / ?\n"
        "  daftar <hari>\n"
        "  harga <kode> <hari>\n"
        "  termurah <hari>"
    )

    def __init__(
        self,
        daftar: DaftarHarga,
        alat: list[AlatTani],
    ) -> None:
        self._daftar = daftar
        self._alat = list(alat)

    def _harga_satu_alat(self, kode: str, hari: int) -> str:
        for alat in self._alat:
            if alat.kode == kode:
                biaya = alat.biaya_sewa(hari)
                return (
                    f"{alat.nama}, {hari} hari: "
                    f"{AlatTani.format_rupiah(biaya)}"
                )

        return f"Alat berkode {kode} tidak ada dalam daftar."

    def jalankan(self, perintah: str) -> str:
        match perintah.strip().lower().split():
            case []:
                return "Perintah kosong. Ketik 'bantuan'."
            case ["bantuan"] | ["?"]:
                return self.BANTUAN
            case ["daftar", hari] if hari.isdigit() and int(hari) >= 1:
                return self._daftar.tabel(int(hari))
            case ["harga", kode, hari] if hari.isdigit() and int(hari) >= 1:
                return self._harga_satu_alat(kode.upper(), int(hari))
            case ["termurah", hari] if hari.isdigit() and int(hari) >= 1:
                alat = self._daftar.termurah(int(hari))
                return f"Termurah untuk {hari} hari: {alat.nama}"
            case [perintah_pertama, *_]:
                return (
                    f"Perintah '{perintah_pertama}' tidak dikenal. "
                    "Ketik 'bantuan'."
                )

        return "Perintah tidak dikenal. Ketik 'bantuan'."