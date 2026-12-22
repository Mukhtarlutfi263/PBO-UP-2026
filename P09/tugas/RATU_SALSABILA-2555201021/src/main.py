"""Program utama praktikum P09: Abstraksi."""

from src.format_nilai import sebagai_teks
from src.model.daftar_harga import DaftarHarga
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor
from src.ui.perintah_konsol import PerintahKonsol


def main() -> None:
    """Menampilkan demonstrasi abstraksi dan perintah konsol."""
    alat: list[Traktor | PompaAir | Perontok] = [
        Traktor("TR-01", "Traktor Roda Dua", 150_000, 8),
        PompaAir("PA-01", "Pompa Air", 75_000, 600),
        Perontok("PR-01", "Mesin Perontok Padi", 200_000, 900),
    ]

    daftar = DaftarHarga(alat)
    konsol = PerintahKonsol(daftar)

    print("=== DEMONSTRASI PBO P09 ===")
    print("\nJumlah alat:", daftar.jumlah_alat)

    print("\n--- DAFTAR HARGA SEWA ---")
    print(konsol.jalankan("daftar 1"))
    print("\n--- DAFTAR HARGA SEWA 3 HARI ---")
    print(konsol.jalankan("daftar 3"))

    print("\n--- TOTAL BIAYA SEMUA ALAT ---")
    print(
        "Total:",
        sebagai_teks(daftar.total_bila_semua_disewa(1)),
    )

    print("\n--- ALAT TERMURAH ---")
    print(konsol.jalankan("termurah 1"))

    print("\n--- CONTOH SINGLEDISPATCH ---")
    print("Bilangan bulat:", sebagai_teks(150_000))
    print("Bilangan pecahan:", sebagai_teks(0.25))
    print("Daftar nilai:", sebagai_teks([1000, 0.5, "Riau"]))

    print("\n--- BANTUAN PERINTAH KONSOL ---")
    print(konsol.jalankan("bantuan"))


if __name__ == "__main__":
    main()