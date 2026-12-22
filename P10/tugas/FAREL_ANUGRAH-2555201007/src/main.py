"""Titik masuk program P07: demonstrasi polimorfisme."""

from src.format_nilai import sebagai_teks
from src.model.pegawai import Pegawai, PegawaiHarian, PegawaiTetap
from src.model.penyusun_laporan import PenyusunLaporan
from src.ui.perintah_konsol import PerintahKonsol


def main() -> None:
    """Menampilkan laporan penghasilan pegawai."""
    pegawai: list[Pegawai] = [
        PegawaiTetap(
            "P001",
            "Andi",
            2_000_000,
            200_000,
        ),
        PegawaiHarian(
            "P002",
            "Budi",
            25_000,
            160,
        ),
        Pegawai(
            "P003",
            "Citra",
            1_500_000,
        ),
    ]

    laporan = PenyusunLaporan(pegawai)
    konsol = PerintahKonsol(laporan)

    print("=== SISTEM LAPORAN PENGHASILAN PEGAWAI ===")
    print("\n=== REKAP PENGHASILAN ===")

    for nama, penghasilan in laporan.rekap_penghasilan():
        print(f"{nama}: {sebagai_teks(penghasilan)}")

    print("\n=== PEGAWAI DENGAN PENGHASILAN TERTINGGI ===")
    tertinggi = laporan.tertinggi()
    print(
        f"{tertinggi.nama}: "
        f"{sebagai_teks(tertinggi.hitung_penghasilan())}"
    )

    print("\n=== TOTAL PENGHASILAN ===")
    print(sebagai_teks(laporan.total_penghasilan()))

    print("\n=== CONTOH PERINTAH KONSOL ===")
    for perintah in ("bantuan", "rekap", "tertinggi", "total"):
        print(f"> {perintah}")
        print(konsol.jalankan(perintah))


if __name__ == "__main__":
    main()
