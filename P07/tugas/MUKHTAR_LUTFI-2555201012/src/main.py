"""Program utama demonstrasi polimorfisme P07."""

from src.format_nilai import sebagai_teks
from src.model.alat_tani import AlatTani
from src.model.daftar_harga import DaftarHarga
from src.model.pegawai import Pegawai
from src.model.pegawai_harian import PegawaiHarian
from src.model.pegawai_kontrak import PegawaiKontrak
from src.model.pegawai_tetap import PegawaiTetap
from src.model.penyusun_laporan import PenyusunLaporan
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor
from src.ui.perintah_konsol import terjemahkan_perintah


def tampilkan_laporan_pegawai() -> None:
    """Menampilkan laporan penghasilan pegawai."""
    daftar_pegawai: list[Pegawai] = [
        PegawaiTetap("001", "Andi", 150000, 500000),
        PegawaiKontrak("002", "Budi", 120000, 2),
        PegawaiHarian("003", "Citra", 100000, 80000),
    ]

    laporan = PenyusunLaporan(daftar_pegawai)
    perintah = terjemahkan_perintah("daftar 5")

    print("=== LAPORAN PENGHASILAN PEGAWAI ===")

    if perintah[0] == "daftar":
        jumlah_hari = int(perintah[1])

        for nama, penghasilan in laporan.rekap_penghasilan(jumlah_hari):
            print(f"{nama}: {sebagai_teks(penghasilan)}")

        nama, penghasilan = laporan.penghasilan_tertinggi(jumlah_hari)
        print(f"Penghasilan tertinggi: {nama} ({sebagai_teks(penghasilan)})")

        print(
            "Total penghasilan:",
            sebagai_teks(laporan.total_penghasilan(jumlah_hari)),
        )


def tampilkan_daftar_harga() -> None:
    """Menampilkan daftar harga alat pertanian secara polimorfik."""
    alat: list[AlatTani] = [
        Traktor("TR-01", "Traktor", 150000, 12),
        PompaAir("PA-01", "Pompa Air", 100000, 100),
        Perontok("PR-01", "Perontok", 120000, 500),
    ]

    daftar = DaftarHarga(alat)
    jumlah_hari = 2

    print("\n=== DAFTAR HARGA ALAT PERTANIAN ===")

    for nama, biaya in daftar.biaya_semua(jumlah_hari):
        print(f"{nama}: {sebagai_teks(biaya)}")

    termurah = daftar.termurah(jumlah_hari)
    print(f"Alat termurah: {termurah.nama}")
    print(
        "Total jika semua alat disewa:",
        sebagai_teks(daftar.total_bila_semua_disewa(jumlah_hari)),
    )


def main() -> None:
    """Menjalankan demonstrasi materi P07."""
    tampilkan_laporan_pegawai()
    tampilkan_daftar_harga()


if __name__ == "__main__":
    main()
