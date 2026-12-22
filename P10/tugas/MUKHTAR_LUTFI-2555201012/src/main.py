"""Program utama praktikum PBO P10."""

from src.kios import Kios
from src.model.alat_tani import AlatTani
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor


def tampilkan_kios() -> None:
    """Menampilkan contoh pengelolaan produk kios."""
    produk = Kios(
        kode="BRG001",
        nama_produk="Beras",
        harga_modal=10000,
        harga_jual=12000,
        stok=20,
    )

    print(Kios.NAMA_KIOS)
    print("-" * 48)
    print(f"{'Kode':<10} {'Nama Produk':<15} {'Harga Jual':>12} {'Stok':>6}")
    print("-" * 48)
    print(
        f"{produk.kode:<10} "
        f"{produk.nama_produk:<15} "
        f"{produk.harga_jual:>12,} "
        f"{produk.stok:>6}"
    )


def tampilkan_alat_tani() -> None:
    """Menampilkan contoh pewarisan kelas AlatTani."""
    print("\nPRAKTIKUM ALAT TANI")
    print("-" * 60)

    print(f"Jumlah alat sebelum dibuat: {AlatTani.jumlah_terdaftar()}")

    daftar_alat: list[AlatTani] = [
        Traktor("TR-01", "Traktor", 150000, 8),
        PompaAir("PA-01", "Pompa Air", 75000, 100),
        Perontok("PR-01", "Mesin Perontok", 100000, 500),
    ]

    print("-" * 60)

    for alat in daftar_alat:
        status = (
            "Wajar"
            if AlatTani.tarif_wajar(alat.tarif_harian)
            else "Tidak wajar"
        )
        print(
            f"{alat.keterangan()} | {status}"
        )

    print("-" * 60)
    print(f"Jumlah alat setelah dibuat: {AlatTani.jumlah_terdaftar()}")


def main() -> None:
    """Menjalankan demonstrasi program."""
    tampilkan_kios()
    tampilkan_alat_tani()


if __name__ == "__main__":
    main()
