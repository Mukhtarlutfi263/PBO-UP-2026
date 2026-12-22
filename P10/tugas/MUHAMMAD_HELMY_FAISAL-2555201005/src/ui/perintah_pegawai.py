from src.format_laporan import format_nilai
from src.model.penyusun_laporan import PenyusunLaporan


class PerintahPegawai:
    """Penerjemah perintah konsol laporan pegawai berbasis pernyataan match."""

    BANTUAN = (
        "Perintah tersedia:\n"
        "  bantuan | ?           -> tampilkan daftar perintah\n"
        "  rekap <hari>          -> tampilkan rekap penghasilan semua pegawai\n"
        "  gaji <nip> <hari>     -> cek penghasilan satu pegawai\n"
        "  tertinggi <hari>      -> tampilkan pegawai berpenghasilan tertinggi\n"
        "  terendah <hari>       -> tampilkan pegawai berpenghasilan terendah\n"
        "  total <hari>          -> tampilkan total seluruh penghasilan"
    )

    def __init__(self, laporan: PenyusunLaporan) -> None:
        self._laporan = laporan

    def _penghasilan_satu_pegawai(self, nip: str, jumlah_hari: int) -> str:
        pegawai = self._laporan.cari_pegawai(nip)
        if pegawai is None:
            return f"Pegawai dengan NIP {nip} tidak ditemukan."
        nominal = format_nilai(pegawai.hitung_penghasilan(jumlah_hari))
        return f"{pegawai.nama} ({jumlah_hari} hari): {nominal}"

    def jalankan(self, perintah: str) -> str:
        match perintah.strip().lower().split():
            case []:
                return "Perintah kosong. Ketik 'bantuan'."
            case ["bantuan"] | ["?"]:
                return self.BANTUAN
            case ["rekap", hari] if hari.isdigit() and int(hari) > 0:
                return self._laporan.tabel_rekap(int(hari))
            case ["gaji", nip, hari] if hari.isdigit() and int(hari) > 0:
                return self._penghasilan_satu_pegawai(nip.upper(), int(hari))
            case ["tertinggi", hari] if hari.isdigit() and int(hari) > 0:
                pegawai = self._laporan.tertinggi(int(hari))
                nominal = format_nilai(pegawai.hitung_penghasilan(int(hari)))
                return f"Penghasilan tertinggi ({hari} hari): {pegawai.nama} - {nominal}"
            case ["terendah", hari] if hari.isdigit() and int(hari) > 0:
                pegawai = self._laporan.terendah(int(hari))
                nominal = format_nilai(pegawai.hitung_penghasilan(int(hari)))
                return f"Penghasilan terendah ({hari} hari): {pegawai.nama} - {nominal}"
            case ["total", hari] if hari.isdigit() and int(hari) > 0:
                total = format_nilai(self._laporan.total_penghasilan(int(hari)))
                return f"Total penghasilan ({hari} hari): {total}"
            case [perintah_pertama, *_]:
                return f"Perintah '{perintah_pertama}' tidak dikenal. Ketik 'bantuan'."
            case _:
                return "Perintah tidak dikenal."